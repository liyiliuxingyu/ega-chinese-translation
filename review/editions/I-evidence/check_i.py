"""按 EGA 第一卷合订稿与单卷本的共有标记复查登记表，仅用标准库。"""
import argparse
import bisect
from collections import Counter, defaultdict
import csv
import hashlib
from pathlib import Path
import re


ROOT = Path(__file__).resolve().parent
PARTS = ('text/introduction.tex', 'text/ch0_01_07.tex', 'text/ch1.tex',
         'backmatter/volume_I.tex')
PAGE = re.compile(r'\\hypertarget\{((?:orig|leaf):I:(?:\d+|bibliography))\}')
ITEM = re.compile(r'\\ega(par|statement)\{([\d.]+)\}')
LINK = re.compile(r'\\(?:hyperlink\{([^{}]+)\}|hyperref\[([^\]]+)\])(?=\{)')
TAG = re.compile(r'\\tag\{(\d+\.\d+\.\d+\.\d+)\}\s*\\label\{([^{}]+)\}')
DISPLAY = re.compile(r'\\begin\{(equation|align)\}([\s\S]*?)\\end\{\1\}')
TIKZ = re.compile(r'\\begin\{(tikzcd|tikzpicture)\}([\s\S]*?)\\end\{\1\}')
NOTE = re.compile(r'\\(origfootnote|footnotetext|transnote|footnote)\{|'
                  r'\\textsuperscript\{1\}\\textbf\{(作者原注。)\}')
BLANK = (9, 214, 215)
NAMES = {n: ('leaf:I:'+str(n) if n <= 3 else
             'orig:I:bibliography' if n == 213 else
             '' if n in BLANK else 'orig:I:'+str(n+1))
         for n in range(1, 228)}
READERS = {t: n for n, t in NAMES.items() if t}
ORDER = [NAMES[j] for j in list(range(4, 228)) + [2, 3, 1] if NAMES[j]]
SECTIONS = ('equations', 'diagrams', 'subitems', 'footnotes', 'pages', 'references', 'bibliography')


def require(condition, context):
    if not condition:
        raise ValueError(context)


def read(path):
    return Path(path).read_text(encoding='utf-8-sig')


def table(name):
    with (ROOT/(name+'.csv')).open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def clean(s):
    return re.sub(r'(?m)(?<!\\)%[^\n]*', '', s)


def norm(s):
    # 分卷时移除跨卷链接指令，保留其显示参数及花括号。
    s = re.sub(r'\\allowbreak\b', '', s)
    s = re.sub(r'\\begingroup\\rightskip=0pt plus 1\.6em\\relax ([\s\S]*?)\\par\\endgroup',
               r'\1', s)
    return re.sub(r'\s+', '', LINK.sub('', s))


def digest(s):
    return hashlib.sha256(norm(s).encode('utf-8')).hexdigest()


def group(s, start):
    """读打开花括号以后的正文，忽略已转义括号，允许嵌套参数。"""
    depth = 1
    for m in re.finditer(r'\\[{}\\]|[{}]', s[start:]):
        if m[0] == '{':
            depth += 1
        elif m[0] == '}':
            depth -= 1
        if depth == 0:
            return s[start:start+m.start()]
    raise ValueError('参数的花括号未闭合 '+s[start:start+50])


def split(s):
    out = []
    for name in PARTS:
        a, b = '% BEGIN '+name, '% END '+name
        require(s.count(a) == s.count(b) == 1 and s.index(a) < s.index(b),
                '缺少或重复的分段标记 '+name)
        out.append(clean(s[s.index(a):s.index(b)]))
    return '\n'.join(out)


def idrow(n):
    return {'文件页': str(n), '原印页': str(n+1) if n >= 4 and
            n not in BLANK and n != 213 else '未印'}


def chapter(n):
    return '0' if n < 78 else '1'


def targets(s, v, bound):
    # 显式目标和由校本宏生成的目标分开统计。
    text = clean(s) if bound else v
    keys = Counter(re.findall(r'\\hypertarget\{([^{}]+)\}', text))
    labels = Counter(re.findall(r'\\label\{([^{}]+)\}', text))
    i = v.index(r'\chapter{概形的语言}')
    for c, part in [('0', v[:i]), ('1', v[i:])]:
        keys.update('para:'+c+':'+m[2] for m in ITEM.finditer(part))
    if bound:
        for c, start, stop in [('2', 'text/ch2.tex', 'text/ch3_01_05.tex'),
                               ('3', 'text/ch3_01_05.tex', 'continuations/v28_iv1_intro_1_2.tex')]:
            part = clean(s[s.index('% BEGIN '+start):s.index('% BEGIN '+stop)])
            keys.update('para:'+c+':'+m[2] for m in ITEM.finditer(part))
        keys.update('errata:I:'+x for x in re.findall(r'\\erritem\{([^{}]+)\}', text))
        keys.update('errIII:'+x for x in re.findall(r'\\errIII\{([^{}]+)\}', text))
    return keys, labels


def audit(s):
    v = split(s)
    bound = '% BEGIN text/ch2.tex' in s
    data = {k: [] for k in SECTIONS}
    require(not re.search(r'\\(?:includegraphics|pdfximage|input|include|includepdf)\b', v),
            '第一卷正文出现外置图像或文件调用，请核实可编辑性')
    pages = list(PAGE.finditer(v))
    require([m[1] for m in pages] == ORDER, '第一卷的原页、档案页或书目定位有变')
    breaks = [m.start() for m in pages]
    chunks = {READERS[m[1]]: v[m.end():j] for m, j in zip(pages, breaks[1:]+[len(v)])}

    def page(pos):
        idx = bisect.bisect_right(breaks, pos)-1
        require(idx >= 0, '原页目标之前出现待登记对象')
        return READERS[pages[idx][1]]

    keys, labels = targets(s, v, bound)
    require(all(keys[t] == 1 for t in ORDER), '原页定位目标不唯一')
    named = {}
    for m in ITEM.finditer(v):
        attached = PAGE.match(v, m.end())
        n = page(m.end() if attached else m.start())
        t = 'para:'+chapter(n)+':'+m[2]
        require(keys[t] == 1 and t not in named, '条号重缺 '+t)
        named[t] = n
        if m[2].count('.') == 3:
            desc = '条' if m[1] == 'par' else group(v, m.end()+1)
            data['subitems'].append(dict(idrow(n), 条号=m[2], 体裁=desc, 目标=t))
    counts = Counter()
    maprefs = defaultdict(list)
    local = set(named) | set(re.findall(r'\\hypertarget\{([^{}]+)\}', v)) | set(
        re.findall(r'\\label\{([^{}]+)\}', v))
    for m in LINK.finditer(v):
        t = m[1] or m[2]
        target = keys if m[1] else labels
        require(target[t] == 1, '引用目标不唯一 '+t)
        display = group(v, m.end()+1)
        if t.startswith(('para:', 'eq:')):
            require(display == t.split(':')[-1], '条号或公式号与目标不符 '+t+' '+display)
        if t.startswith(('orig:I:', 'leaf:I:')) and display.isdigit():
            require(display == ('215' if t == 'orig:I:bibliography' else t.split(':')[-1]),
                    '原印页号与目标不符 '+t)
        counts[t] += 1
        maprefs[t].append((page(m.start()), display))
    for t, seq in sorted(maprefs.items()):
        data['references'].append(dict(目标=t, 范围='卷内' if t in local else '跨卷',
                                       次数=str(len(seq)), 引用所在文件页=' '.join(str(n) for n, _ in seq),
                                       引用位置指纹=digest(repr(seq))))
    nums = set()
    tagged = []
    for m in DISPLAY.finditer(v):
        # 三个 align 各有两行。equation 内可能含 TikZ、split 等多行结构，须取整式。
        rows = m[2].split(r'\\') if m[1] == 'align' else [m[2]]
        for row in rows:
            ms = list(TAG.finditer(row))
            require(len(ms) == 1, '式号缺失、重号或未紧接公式标签 '+row[:100])
            n = page(m.start())
            num, t = ms[0].groups()
            require(t == 'eq:'+chapter(n)+':'+num and labels[t] == 1,
                    '公式标签有误 '+t)
            require((chapter(n), num) not in nums, '重号 '+num)
            require('para:'+chapter(n)+':'+num.rsplit('.', 1)[0] in named,
                    '公式缺少所属条 '+num)
            nums.add((chapter(n), num))
            tagged.append((m.start(), m.end(), num))
            data['equations'].append(dict(idrow(n), 公式号=num, 标签=t,
                    形式='带号图' if r'\begin{tikzcd}' in row else '公式',
                    卷内回引=str(counts[t]), 源码指纹=digest(row)))
    require(len(nums) == v.count(r'\tag{') == len(re.findall(r'\\label\{eq:', v)) == 79,
            '公式数、公式标签数或式号数有变')
    for d in data['subitems']:
        key = (d['目标'].split(':')[1], d['条号'])
        require(key not in nums, '条号与公式号重复 '+str(key))
        nums.add(key)
    require(len(nums) == 93, '四层条号与式号总数有变')
    for c, a in nums:
        stem, end = a.rsplit('.', 1)
        require(all((c, stem+'.'+str(i)) in nums for i in range(1, int(end))),
                '四层编号中断 '+a)
    figures = data['diagrams']
    for m in TIKZ.finditer(v):
        # 117 页的原页目标在首个图元中，须读完整个图。
        n = page(m.end()-1)
        tag = next((t for a, b, t in tagged if a < m.start() < b), '')
        body = m[2]
        arrows = re.findall(r'\\arrow\[([lrud]+)(?=,|\])', body)
        require(len(arrows) == len(re.findall(r'\\(?:arrow|ar)\b', body)), '箭头形式有变')
        figures.append(dict(idrow(n), 图序=str(len(figures)+1), 环境=m[1], 式号=tag,
                            箭头数=str(len(arrows)), 方向码=' '.join(arrows),
                            闭合路径数=str(len(re.findall(r'--\s*cycle\b', body))),
                            源码指纹=digest(body)))
    require(len(figures) == 67 and v.count(r'\begin{tikzcd}') == 66 and
            v.count(r'\begin{tikzpicture}') == 1 and
            sum(int(x['箭头数']) for x in figures) == 277, '图式、题页图形或箭头数有变')
    require([x['式号'] for x in figures if x['式号']] ==
            [x['公式号'] for x in data['equations'] if x['形式'] == '带号图'], '带号图交叉核验失败')
    notes = data['footnotes']
    for m in NOTE.finditer(v):
        n = page(m.start())
        if m[2]:
            body = v[m.end():].split('\n', 1)[0]
            kind, title = '原注', '索引原注'
        else:
            body = group(v, m.end())
            title = {'origfootnote': '原注', 'transnote': '译注'}.get(m[1])
            if not title:
                prefix = r'\textbf{'
                require(body.startswith(prefix), '无明示来源的脚注 '+body[:55])
                heading = LINK.sub('', group(body, len(prefix)))
                title = heading.replace('{', '').replace('}', '').rstrip('。：')
            kind = ('原注' if title == '原注' else '作者后出校改' if title.startswith('作者')
                    else '译者补证或反例' if re.search(r'补证|反例', title) else '译注及说明')
        notes.append(dict(idrow(n), 注序=str(len(notes)+1), 形式=m[1] or '索引表下',
                          类别=kind, 标识=title, 源码指纹=digest(body)))
    require(len(notes) == 437 and sum(x['类别'] == '原注' for x in notes) == 16 and
            v.count(r'\footnotemark') == 1 and v.count(r'\footnotetext{') == 1,
            '脚注总数或原注数有变')
    cites = defaultdict(list)
    for m in re.finditer(r'\\cite(?:\[[^]]+\])?\{([^}]+)\}', v):
        for key in m[1].split(','):
            cites[key].append(page(m.start()))
    bibs = list(re.finditer(r'\\bibitem(?:\[[^]]+\])?\{([^}]+)\}', v))
    expected = ['b'+str(j) for j in range(1, 23)]
    require([m[1] for m in bibs] == expected and set(cites) <= set(expected),
            '书目编号重缺、乱序或引用无落点')
    ends = [m.start() for m in bibs[1:]]+[v.index(r'\end{thebibliography}')]
    for m, end in zip(bibs, ends):
        # 首条的书目目标紧接 \bibitem{b1}，以条文结束处判定。
        require(page(end-1) == 213, '书目文件页有变')
        entries = cites[m[1]]
        data['bibliography'].append(dict(序号=m[1][1:], 键=m[1], 引用数=str(len(entries)),
                            引用所在文件页=' '.join(map(str, entries)), 源码指纹=digest(v[m.start():end])))
    require(v.count('$') % 2 == 0 and len(re.findall(r'(?<!\\)\\\[', v)) ==
            len(re.findall(r'(?<!\\)\\\]', v)), '数学分隔符数量不匹配')
    for n, name in NAMES.items():
        part = chunks.get(n, '')
        tally = {k: str(sum(x['文件页'] == str(n) for x in data[k])) for k in SECTIONS[:4]}
        data['pages'].append(dict(idrow(n), 目标=name, 条号数=str(sum(j == n for j in named.values())),
            公式数=tally['equations'], 图形数=tally['diagrams'], 四层条号数=tally['subitems'],
            注数=tally['footnotes'], 行内定界符数=str(part.count('$')),
            无号行间式起数=str(len(re.findall(r'(?<!\\)\\\[|\\begin\{align\*\}', part))),
            源码指纹=digest(part) if name else ''))
    return data, bound


def verify(book, strict=False, sources=None):
    data, bound = audit(read(book))
    changes = []
    for k, entries in data.items():
        rows = table(k)
        if k == 'references' and not bound:
            rows = [x for x in rows if x['范围'] == '卷内']
        require(len(entries) == len(rows), k+' 行数有变')
        for j, (left, right) in enumerate(zip(entries, rows), 2):
            for key, value in left.items():
                if right.get(key) == value:
                    continue
                if key == '源码指纹':
                    changes.append((k, j))
                else:
                    raise ValueError((k, j, key, value, right.get(key)))
    if sources:
        for r in table('sources'):
            h = hashlib.sha256()
            with (sources/r['原件']).open('rb') as f:
                for block in iter(lambda: f.read(1 << 20), b''):
                    h.update(block)
            require(h.hexdigest() == r['SHA256'], '法文底本指纹不符 '+r['原件'])
    if changes:
        print('源码指纹变化，需回看以下 CSV 行', changes)
        require(not strict, '严格模式下不接受变更')
    print('合订稿' if bound else '第一卷', '登记结构通过。文件页', len(data['pages']),
          '，带号公式', len(data['equations']), '，交换图 66，题页图形 1，原注 16，书目 22，链接',
          sum(int(x['次数']) for x in data['references']))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='复查第一卷的图、式、原注、书目、页标和引文')
    parser.add_argument('book', type=Path, help='EGA-I.tex 或 single.tex')
    parser.add_argument('--sources', type=Path, help='包含 sources.csv 所列底本的目录')
    parser.add_argument('--strict', action='store_true', help='同时核对正文及逐项源码指纹')
    args = parser.parse_args()
    verify(args.book, args.strict, args.sources)
