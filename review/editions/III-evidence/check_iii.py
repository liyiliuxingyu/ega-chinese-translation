"""按 EGA 第三卷合订本与分卷本复查图式、条目、注释和页标，只用标准库。"""
import argparse
import bisect
from collections import Counter, defaultdict
import csv
import hashlib
from pathlib import Path
import re


ROOT = Path(__file__).resolve().parent
PARTS = (('text/ch0_08_13.tex', 'text/ch0_08_13.tex'),
         ('text/ch3_01_05.tex', 'continuations/iii2_78_79.tex'),
         ('backmatter/volume_III_1.tex', 'backmatter/errata_III_2.tex'))
PAGE = re.compile(r'\\hypertarget\{((?:orig|leaf):III\.[12]:\d+)\}')
ITEM = re.compile(r'\\ega(par|statement|p|s)\{([\d.]+)\}')
LINK = re.compile(r'\\(?:hyperlink\{([^{}]+)\}|hyperref\[([^\]]+)\])(?=\{)')
TAG = re.compile(r'\\tag\{([^{}]+)\}')
DISPLAY = re.compile(r'\\begin\{(equation|align)\}([\s\S]*?)\\end\{\1\}|(?<!\\)\\\[([\s\S]*?)(?<!\\)\\\]')
TIKZ = re.compile(r'\\begin\{(tikzcd|tikzpicture)\}([\s\S]*?)\\end\{\1\}')
NOTE = re.compile(r'\\(origfootnote|footnotetext|transnote|footnote|orig|cmt)\{')
SECTIONS = ('equations', 'diagrams', 'subitems', 'footnotes', 'headings', 'pages',
            'references', 'bibliography', 'errata')
# 1—164、201—290 为内部排序键。CSV 始终分栏写分册号和实际文件页。
NAMES = {n: ('leaf:III.1:1' if n == 1 else
             'orig:III.1:'+str({158: 162, 159: 161}.get(n, n+3)) if n <= 164 else
             'leaf:III.2:'+str(n-200) if n <= 203 else 'orig:III.2:'+str(n-199))
         for n in (*range(1, 165), *range(201, 291))}
READERS = {t: n for n, t in NAMES.items()}
ORDER = [NAMES[j] for j in (*range(2, 158), *range(204, 280), *range(158, 165),
                           1, 201, 202, 203, *range(280, 291))]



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
    # 两种版式在换页、节题折行、记号索引断行和跨卷链接上有别。
    s = s.replace(r'\vspace{0pt minus 2pt}', '')
    title = '对固有态射的应用　III．Euler--Poincaré 特征数与 Hilbert 多项式的不变性'
    s = s.replace(r'\subsection['+title+']{'+title.replace('　', r'\\')+'}',
                  r'\subsection{'+title+'}')
    s = re.sub(r'(?m)^\{\\raggedright (\\notationitem\{.*)\\par\}$', r'\1', s)
    s = s.replace(r'$\newline $Z_{\mathrm I}^p(K^{\bullet,j})',
                  r'\allowbreak\ Z_{\mathrm I}^p(K^{\bullet,j})')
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
    for first, last in PARTS:
        a, b = '% BEGIN '+first, '% END '+last
        require(s.count(a) == s.count(b) == 1 and s.index(a) < s.index(b),
                '缺少或重复的分段标记 '+first)
        out.append(clean(s[s.index(a):s.index(b)]))
    return '\n'.join(out)


def code(n):
    return str(n//200+1)+'-'+str(n % 200)


def idrow(n):
    local = int(NAMES[n].rsplit(':', 1)[1])
    blank = n in (77, 157, 283)
    return dict(分册=str(n//200+1), 文件页=str(n % 200),
                本册定位='附页' if n in (1, 201, 202, 203) else str(local),
                连续页='未印' if blank or n in (1, 201, 202, 203) else
                str(local+(344 if n < 200 else 132)))


def targets(s, v, bound):
    text = clean(s) if bound else v
    keys = Counter(re.findall(r'\\hypertarget\{([^{}]+)\}', text))
    labels = Counter(re.findall(r'\\label\{([^{}]+)\}', text))
    if bound:
        order = ['text/ch0_01_07.tex', 'text/ch1.tex', 'text/ch2.tex',
                 'text/ch3_01_05.tex', 'continuations/v28_iv1_intro_1_2.tex']
        cuts = [s.index('% BEGIN '+f) for f in order]
        parts = [clean(s[i:j]) for i, j in zip(cuts, cuts[1:])]
        keys.update('errata:I:'+x for x in re.findall(r'\\erritem\{([^{}]+)\}', text))
    else:
        i = v.index(r'\chapter{凝聚层的上同调研究}')
        parts = [v[:i], '', '', v[i:]]
    for c, body in enumerate(parts):
        keys.update('para:'+str(c)+':'+m[2] for m in ITEM.finditer(body)
                    if m[1] in ('par', 'statement'))
    blocks = re.split(r'(?:\\renewcommand\{\\newscope\}|\\def\\newscope)\{([^}]+)\}', text)
    for scope, body in zip(blocks[1::2], blocks[2::2]):
        keys.update('new:'+scope+':'+m[2] for m in ITEM.finditer(body) if m[1] in ('p', 's'))
    keys.update('errIII:'+x for x in re.findall(r'\\errIII\{([^{}]+)\}', text))
    return keys, labels


def audit(s):
    v = split(s)
    bound = '% BEGIN text/ch2.tex' in s
    data = {k: [] for k in SECTIONS}
    require(not re.search(r'\\(?:includegraphics|pdfximage|input|include|includepdf)\b', v),
            '第三卷出现外置图像或文件调用，请核实可编辑性')
    pages = list(PAGE.finditer(v))
    require([m[1] for m in pages] == ORDER, '两册的原页定位次序有变')
    breaks = [m.start() for m in pages]
    chunks = {READERS[m[1]]: v[m.end():j] for m, j in zip(pages, breaks[1:]+[len(v)])}
    chunks[2] = v[:breaks[0]] + chunks[2]

    def page(pos):
        idx = max(0, bisect.bisect_right(breaks, pos)-1)
        return READERS[pages[idx][1]]

    keys, labels = targets(s, v, bound)
    require(all(keys[t] == 1 for t in ORDER), '原页定位目标不唯一')
    chapter = v.index(r'\chapter{凝聚层的上同调研究}')
    named = {}
    for m in ITEM.finditer(v):
        # 原页标记可能紧接条题和别名目标。十二处条题均在新页首行。
        attached = re.match(r'(?:\{[^{}]+\})?(?:\\hypertarget\{(?!orig)[^{}]+\}\{\})?'
                            r'\s*\\hypertarget\{(orig:[^}]+)\}', v[m.end():m.end()+150])
        n = READERS[attached[1]] if attached else page(m.start())
        pref = ('new:III-2:' if m[1] in ('p', 's') else
                'para:0:' if m.start() < chapter else 'para:3:')
        t = pref+m[2]
        require(keys[t] == 1 and t not in named, '条号重缺 '+t)
        named[t] = n
        if m[2].count('.') == 3:
            desc = '条' if m[1] in ('p', 'par') else group(v, m.end()+1)
            data['subitems'].append(dict(idrow(n), 条号=m[2], 体裁=desc, 目标=t))
    require(len(named) == 556 and len(data['subitems']) == 35, '条目数量有变')
    counts = Counter()
    maprefs = defaultdict(list)
    local = set(named) | set(re.findall(r'\\hypertarget\{([^{}]+)\}', v)) | set(
        re.findall(r'\\label\{([^{}]+)\}', v))
    local.update('errIII:'+x for x in re.findall(r'\\errIII\{([^{}]+)\}', v))
    for m in LINK.finditer(v):
        t = m[1] or m[2]
        target = keys if m[1] else labels
        require(target[t] == 1, '引用目标重缺 '+t+' '+str(target[t]))
        display = group(v, m.end()+1)
        if re.fullmatch(r'\d+\.\d+\.\d+(?:\.\d+)?', display):
            expected = {'ss:0:11.4:bounds': '11.4.4',
                        'lim:0:13.7.5.1:proof': '13.7.5.1'}.get(t, t.split(':')[-1])
            require(display == expected, '条号或式号与目标不符 '+t+' '+display)
        if t in READERS and display.isdigit():
            require(display == t.split(':')[-1] or (t, display) == ('orig:III.1:5', '2'),
                    '显示页与定位不符 '+t+' '+display)
        counts[t] += 1
        maprefs[t].append((code(page(m.start())), display))
    require(all(counts[t] for t in ORDER), '仍有无回引的文件页')
    for t, seq in sorted(maprefs.items()):
        data['references'].append(dict(目标=t, 范围='卷内' if t in local else '跨卷',
                                       次数=str(len(seq)), 引用所在文件页=' '.join(p for p, _ in seq),
                                       引用位置指纹=digest(repr(seq))))
    tagged = []
    eqs = data['equations']
    used = set()
    specials = {91: ('$*_n$', 'lim:0:13.2.3:s1'), 92: ('$**_n$', 'lim:0:13.2.3:s2'),
                93: ('$***_n$', 'lim:0:13.2.3:s3'), 113: ('13.7.5.1', 'lim:0:13.7.5.1:proof'),
                267: ('6.6.7,$t$', 'hypt:3:6.6.7.t'), 324: ('补一', 'r209:eq1'),
                325: ('补二', 'r209:eq2')}
    for m in DISPLAY.finditer(v):
        if m[3] is not None and not TAG.search(m[3]):
            continue
        rows = m[2].split(r'\\') if m[1] == 'align' else [m[2] or m[3]]
        for row in rows:
            ms = list(TAG.finditer(row))
            require(len(ms) == 1, '式号缺失或重号 '+row[:90])
            n = page(m.start())
            num = ms[0][1]
            i = len(eqs)+1
            tail = row[ms[0].end():]
            match = re.match(r'\s*\\(label|hypertarget)\{([^{}]+)\}', tail)
            if match:
                t = match[2]
                require((labels if match[1] == 'label' else keys)[t] == 1, '定位不唯一 '+t)
            else:
                t = 'rep:0:'+num
                require(i < 11 and keys[t] == 1 and
                        v[:m.start()].rstrip().endswith(r'\hypertarget{'+t+'}{}'),
                        '式前定位不符 '+num)
            require(t not in used, '式号共用定位 '+t)
            used.add(t)
            if i in specials:
                require((num, t) == specials[i], '特殊式号与定位不符 '+t)
            else:
                require(re.fullmatch(r'\d+\.\d+\.\d+\.\d+', num) and t.endswith(':'+num),
                        '式号与定位不符 '+num+' '+t)
            alias = 'eq:0:12.1.3.5' if num == '12.1.3.5' else ''
            if alias:
                require(labels[alias] == 1 and r'\label{'+alias+'}' in row, '并存标签丢失')
            tagged.append((m.start(), m.end(), num))
            eqs.append(dict(idrow(n), 式序=str(i), 公式号=num, 目标=t, 另标=alias,
                       来源='译者补证' if i in (324, 325) else '原著',
                       形式='带号图' if r'\begin{tikzcd}' in row else '公式',
                       卷内回引=str(counts[t]+counts[alias]), 源码指纹=digest(row)))
    require(len(eqs) == v.count(r'\tag{') == 374 and v.count(r'\label{eq:') == 115 and
            Counter(x['公式号'] for x in eqs).most_common(1) == [('13.7.5.1', 2)] and
            len(set(x['公式号'] for x in eqs)) == 373, '公式、标签或重号有变')
    require({x['条号'] for x in data['subitems']} & {x['公式号'] for x in eqs} == {'5.1.3.1'},
            '条与式同号情形有变')
    figures = data['diagrams']
    for m in TIKZ.finditer(v):
        n = page(m.start())
        tag = next((t for a, b, t in tagged if a < m.start() < b), '')
        body = m[2]
        arrows = re.findall(r'\\arrow\[([lrud]+)(?=,|\])', body)
        require(len(arrows) == len(re.findall(r'\\(?:arrow|ar)\b', body)), '箭头形式有变')
        i = len(figures)+1
        kind = ('译者补图' if i in (10, 39, 87) else '题页图形' if i == 88 else
                '勘误清单二' if i == 89 else '正文图')
        figures.append(dict(idrow(n), 图序=str(i), 来源=kind, 环境=m[1], 式号=tag,
                            箭头数=str(len(arrows)), 方向码=' '.join(arrows),
                            闭合路径数=str(len(re.findall(r'--\s*cycle\b', body))),
                            源码指纹=digest(body)))
    require(len(figures) == 89 and v.count(r'\begin{tikzcd}') == 88 and
            v.count(r'\begin{tikzpicture}') == 1 and
            sum(int(x['箭头数']) for x in figures) == 531, '图数或箭头数有变')
    require([x['式号'] for x in figures if x['式号']] ==
            [x['公式号'] for x in eqs if x['形式'] == '带号图'], '带号图交叉核验失败')
    notes = data['footnotes']
    spans = []
    for m in NOTE.finditer(v):
        n = page(m.start())
        body = group(v, m.end())
        end = m.end()+len(body)+1
        if m[1] == 'cmt':
            title = body
            require(v[end] == '{', '校注缺少正文 '+title)
            body = group(v, end+1)
            end += len(body)+2
        elif m[1] in ('origfootnote', 'orig', 'footnotetext'):
            title = '原注'
        elif m[1] == 'transnote':
            title = '译注'
        else:
            title = body.removeprefix(r'\textbf{').split('。')[0].split('}')[0]
            if title.startswith(('作者勘误见', '据\\hyperlink', '据{清单三 B 第 2 项')):
                title = '作者勘误'
            require(title.startswith(('译', '作者')), '脚注来源待核 '+title)
        kind = ('原注' if title == '原注' else '作者校改兼译者说明' if title.startswith('作者') and
                '译者' in title else '作者后出校改' if title.startswith('作者') else
                '译者补证或反例' if re.search(r'补证|反例', title) else '译注及说明')
        notes.append(dict(idrow(n), 注序=str(len(notes)+1), 形式=m[1], 类别=kind, 标识=title,
                          源码指纹=digest(body)))
        spans.append((m.start(), end))
    require(len(notes) == 419 and [int(x['注序']) for x in notes if x['类别'] == '原注'] ==
            [1, 105, 202, 234, 308, 347, 354, 399] and v.count(r'\footnotemark') == 1,
            '脚注总数或原注位置有变')
    for m in re.finditer(r'\\(NewNote|textbf|textit|emph)\{', v):
        if any(i <= m.start() < j for i, j in spans):
            continue
        body = group(v, m.end())
        if m[1] == 'NewNote':
            title = '编排说明'
        elif body.startswith(('译者', '译注', '作者')) and len(body) < 110:
            title = LINK.sub('', body).replace('{', '').replace('}', '').rstrip('。：')
        else:
            continue
        heads = data['headings']
        heads.append(dict(idrow(page(m.start())), 标题序=str(len(heads)+1),
                          形式=m[1], 标识=title, 源码指纹=digest(body)))
    for m in re.finditer(r'\\item\s+\\hypertarget\{(bib:III\.1:(\d+))\}\{\}([^\n]*)', v):
        require(page(m.start()) == 159 and keys[m[1]] == 1, '续书目页或目标有变')
        data['bibliography'].append(dict(idrow(159), 序号=m[2], 目标=m[1],
            引用数=str(counts[m[1]]), 源码指纹=digest(m[3])))
    require([x['序号'] for x in data['bibliography']] == ['27', '28', '29'], '续书目重缺')
    errata = data['errata']
    for m in re.finditer(r'\\(typo|errIII)\{', v):
        raw = group(v, m.end())
        tag = LINK.sub('', raw).replace('{', '').replace('}', '')
        block = 'A' if m[1] == 'typo' else 'B'
        num = str(sum(x['部分'] == block for x in errata)+1)
        if block == 'B':
            require(num == tag and keys['errIII:'+num] == 1, '清单二 B 的序号或定位异常 '+tag)
        errata.append(dict(idrow(page(m.start())), 部分=block, 宏次序=num, 印字或项号=tag,
                           标头指纹=digest(raw)))
    require(Counter(x['部分'] for x in errata) == {'A': 49, 'B': 30}, '清单二宏数有变')
    require(v.count('$') % 2 == 0 and len(re.findall(r'(?<!\\)\\\[', v)) ==
            len(re.findall(r'(?<!\\)\\\]', v)), '数学分隔符数量不匹配')
    for n, name in NAMES.items():
        part = chunks[n]
        tally = {k: str(sum(x['分册'] == str(n//200+1) and x['文件页'] == str(n % 200)
                            for x in data[k])) for k in SECTIONS[:5]}
        data['pages'].append(dict(idrow(n), 目标=name, 页标回引=str(counts[name]),
            条号数=str(sum(j == n for j in named.values())), 公式数=tally['equations'],
            图形数=tally['diagrams'], 四层条号数=tally['subitems'], 注数=tally['footnotes'],
            另段标识数=tally['headings'], 行内定界符数=str(norm(part).count('$')),
            方括号行间式及无号对齐式起数=str(len(re.findall(r'(?<!\\)\\\[|\\begin\{align\*\}', part))),
            源码指纹=digest(part)))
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
    print('合订稿' if bound else '第三卷', '登记结构通过。文件页', len(data['pages']),
          '，带号公式', len(data['equations']), '，交换图 88，题页图形 1，原注 8，续书目 3，链接',
          sum(int(x['次数']) for x in data['references']))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='复查第三卷的图、式、原注、书目、页标和引文')
    parser.add_argument('book', type=Path, help='EGA-III.tex 或 single.tex')
    parser.add_argument('--sources', type=Path, help='包含 sources.csv 所列底本的目录')
    parser.add_argument('--strict', action='store_true', help='同时核对正文及逐项源码指纹')
    args = parser.parse_args()
    verify(args.book, args.strict, args.sources)
