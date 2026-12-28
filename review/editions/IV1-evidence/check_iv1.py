"""用 R1369 的校读表核对第一分册。输入保留工程标记的合订源码或第四卷源码。"""
import argparse
from bisect import bisect_right
from collections import Counter, defaultdict
import csv
import hashlib
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parent
TABLES = ('pages', 'items', 'headings', 'display', 'equations', 'diagrams', 'footnotes',
          'notes', 'bibliography', 'indices', 'contents', 'errata', 'references')
MARK = re.compile(r'\\hypertarget\{((?:orig|leaf):IV\.1:\d+)\}\{\}')
LINK = re.compile(r'\\(?:hyperlink\{([^{}]+)\}|hyperref\[([^\]]+)\])(?=\{)')
ITEM = re.compile(r'\\ega[ps]\{([\d.]+)\}')
FIG = re.compile(r'\\begin\{(tikzcd|tikzpicture)\}(.*?)\\end\{\1\}', re.S)
DISPLAY = re.compile(r'\\begin\{(equation|align\*)\}(.*?)\\end\{\1\}|(?<!\\)\\\[(.*?)(?<!\\)\\\]', re.S)
FOOT = re.compile(r'\\(orig|origfootnote|footnotetext|footnote|transnote|cmt|NewNote)\{')
EXTRA = {(10,1), (51,2), (63,2), (85,1), (122,1), (122,2), (122,3), (129,5), (129,6)}
FRAMES = (
    ('continuations/v28_ch0_14_15a.tex','continuations/iv0_23_2.tex',list(range(4,221))),
    ('continuations/v28_iv1_intro_1_2.tex','continuations/v28_iv1_10.tex',list(range(221,250))),
    ('backmatter/v28_iv1_front.tex','backmatter/v28_iv1_toc.tex',[1,2,3]+list(range(250,259))),
)
BLACK = bytes(int(i < 128) for i in range(256))


def require(ok, message):
    if not ok:
        raise ValueError(message)


def read(path):
    return path.read_text(encoding='utf-8-sig')


def printed(n):
    return str(n + 1) if n >= 4 else '未印'


def anchor(n):
    return 'orig:IV.1:' + printed(n) if n >= 4 else 'leaf:IV.1:' + str(n)


def group(t, start):
    level = 1
    for m in re.finditer(r'\\[{}\\]|[{}]', t[start:]):
        level += int(m[0] == '{') - int(m[0] == '}')
        if not level:
            return t[start:start + m.start()]
    raise ValueError('未闭合的组 ' + t[start:start + 36])


def text_hash(t):
    return hashlib.sha256(LINK.sub('', t).encode('utf-8')).hexdigest()


def clean(t):
    return re.sub(r'(?m)(?<!\\)%[^\n]*', '', t)


def body(book):
    """将本册三段接成一列。原页只据标记定位，保留跨界公式。"""
    require(len(MARK.findall(book)) == 258, '原页定位数')
    spans = []
    for first, last, wanted in FRAMES:
        start, end = '% BEGIN ' + first, '% END ' + last
        require(book.count(start) == book.count(end) == 1, '工程分段 ' + first)
        raw = book[book.index(start):book.index(end)]
        require(MARK.findall(raw) == [anchor(k) for k in wanted], '页序 ' + first)
        spans.append(clean(raw))
    cut = spans[2].index(r'\head{第四卷第一分册参考文献（续）}')
    v = '\n'.join((spans[2][:cut], spans[0], spans[1], spans[2][cut:]))
    require(not re.search(r'\\(?:includegraphics|include|includepdf|input|pdfximage)\b', v), '外置文件')
    prefix = r'\footnote{\raggedright 译者补证。在（\hyperlink{new:0-IV:18.4.1}{18.4.1}）'
    normal = prefix.replace(r'\raggedright ', '')
    require(v.count(prefix) + v.count(normal) == 1, '第 67 页注的排印位置')
    v = v.replace(prefix, normal)
    require(MARK.findall(v) == [anchor(k) for k in range(1,259)], '原页序列')
    return v


def destinations(book, bound):
    full = clean(book)
    targets = Counter(re.findall(r'\\hypertarget\{([^{}]+)\}', full))
    labels = Counter(re.findall(r'\\label\{([^{}]+)\}', full))
    scopes = re.split(r'(?:\\renewcommand\{\\newscope\}|\\def\\newscope)\{([^}]+)\}', full)
    for scope, block in zip(scopes[1::2], scopes[2::2]):
        targets.update('new:' + scope + ':' + m[1] for m in ITEM.finditer(block))
    if bound:
        start = [book.index('% BEGIN ' + k) for k in ('text/ch0_01_07.tex', 'text/ch1.tex',
                 'text/ch2.tex', 'text/ch3_01_05.tex', 'continuations/v28_iv1_intro_1_2.tex')]
        for j, (a, b) in enumerate(zip(start, start[1:])):
            targets.update('para:' + str(j) + ':' + k for k in
                           re.findall(r'\\ega(?:par|statement)\{([\d.]+)\}', clean(book[a:b])))
        targets.update('errata:I:' + k for k in re.findall(r'\\erritem\{([\d.]+)\}', full))
        targets.update('errIII:' + k for k in re.findall(r'\\errIII\{([\d.]+)\}', full))
        targets.update('cite.' + k for k in re.findall(r'\\bibitem(?:\[[^\]]*\])?\{(b\d+)\}', full))
    return targets, labels


def row(n, **fields):
    result = dict(文件页=n, 原印页=printed(n))
    result.update(fields)
    return result


def audit(book):
    bound = '% BEGIN text/ch2.tex' in book
    targets, labels = destinations(book, bound)
    v = body(book)
    data = {t: [] for t in TABLES}
    marks = list(MARK.finditer(v))
    starts = [m.start() for m in marks]
    def page(pos):
        return max(1, bisect_right(starts, pos))
    sections = {n:v[a:b] for n,(a,b) in enumerate(zip([0]+starts[1:],starts[1:]+[len(v)]),1)}
    local = set(re.findall(r'\\(?:hypertarget|label)\{([^{}]+)\}', v))
    for key in local:
        require(targets[key] + labels[key] == 1, '目标重缺 ' + key)
    entries = {}
    for m in ITEM.finditer(v):
        n, k = page(m.start()), m[1]
        dest = ('new:0-IV:' if n <= 220 else 'new:IV-1:') + k
        require(k not in entries and targets[dest] == 1, '条号 ' + k)
        entries[k] = n
        local.add(dest)
        kind = group(v,m.end()+1) if m[0].startswith(r'\egas') else '条'
        data['items'].append(row(n, 条号=k, 题别=kind, 目标=dest))
    require(len(entries) == 633, '条号数')
    heads = {}
    for m in re.finditer(r'\\(?:sub)?section(?:\[[^\n]*?\])?\{(.+?)\}\\hypertarget\{(heading:[^{}]+)\}\{\}', v):
        n, key = page(m.start()), m[2]
        # 五处排印时先发出节题，紧接下一页的页标，节题归新页。
        if n < 258 and not v[m.end():starts[n]].strip():
            n += 1
        require(key not in heads, '重复节题 ' + key)
        heads[key] = n
        title = m[1].replace(r'\texorpdfstring{\protect\footnotemark}{}','')
        data['headings'].append(row(n, 节号=key.split(':')[-1], 题名=title, 目标=key))
    require(len(heads) == 75, '节题数')
    refs = defaultdict(list)
    for m in LINK.finditer(v):
        key, mode = (m[1], 'hyperlink') if m[1] else (m[2], 'hyperref')
        require((targets if m[1] else labels)[key] == 1, '引文目标 ' + key)
        refs[key].append((page(m.start()), mode, group(v, m.end()+1)))
    for key, links in sorted(refs.items()):
        records = '\n'.join('%d %s %s' % x for x in links)
        data['references'].append(dict(目标=key, 类型=links[0][1], 次数=len(links),
            文件页=' '.join(str(n) for n,_,_ in links), 引文指纹=text_hash(records)))
    return detail(book, data, v, sections, page, heads, entries, refs, local, bound)


def detail(book, data, v, sections, page, heads, entries, refs, local, bound):
    marked, displays, inline = [], data['display'], Counter()
    for n, t in sections.items():
        nd = len(re.findall(r'(?<!\\)\$', t))
        require(nd % 2 == 0, (n, '行内数学定界符'))
        inline[n] = nd // 2
    for m in DISPLAY.finditer(v):
        n = page(m.start())
        typ = m[1] or '无号行间式'
        last = page(m.end() - 1)
        tag = re.findall(r'\\tag\{([\d.]+)\}\s*\\label\{([^{}]+)\}', m[0])
        require(len(tag) == int(typ == 'equation'), (n, '式号、标签未配对'))
        number = ''
        if tag:
            number, key = tag[0]
            require(key == ('eq:0-IV:' if n <= 220 else 'eq:IV:') + number, '式号 ' + key)
            marked.append((m.start(), m.end(), number))
            data['equations'].append(row(n, 式序=len(marked), 式号=number, 目标=key,
                形式='带号图' if FIG.search(m[0]) else '公式', 本册引用数=len(refs.get(key, [])),
                源码指纹=text_hash(m[0])))
        displays.append(row(n, 末文件页=last, 序次=len(displays)+1, 环境=typ, 式号=number,
                            含图数=len(FIG.findall(m[0])), 源码指纹=text_hash(m[0])))
    require(len(marked) == len({k for a,b,k in marked}) == v.count(r'\tag{') == v.count(r'\label{') == 310,
            '带号式的数目或唯一性')
    require(Counter(t['环境'] for t in displays) == {'equation':310, '无号行间式':1043, 'align*':3},
            '行间式数')
    require([(t['文件页'],t['末文件页']) for t in displays if t['文件页'] != t['末文件页']] == [(59,60)],
            '跨页公式')
    seq = Counter()
    for m in FIG.finditer(v):
        n = page(m.start())
        seq[n] += 1
        require(page(m.end()-1) == n, (n, '图跨页'))
        arrows = re.findall(r'\\(?:arrow|ar)\[([lrud]+)(?=,|\])',m[2])
        require(len(arrows) == len(re.findall(r'\\(?:arrow|ar)\b',m[2])), (n, '箭头方向'))
        number = next((k for a,b,k in marked if a < m.start() < b),'')
        origin = '译者补图' if (n,seq[n]) in EXTRA else '原图'
        if n == 2:
            origin = '扉页徽记'
        if n == 51 and seq[n] == 1:
            origin = '原图依清单三改标'
        data['diagrams'].append(row(n, 图序=len(data['diagrams'])+1, 本页图序=seq[n],
                标签=number, 图源=origin, 环境=m[1], 箭头数=len(arrows), 方向=' '.join(arrows),
                源码指纹=text_hash(m[0])))
    require(len(data['diagrams']) == 118 and sum(t['箭头数'] for t in data['diagrams']) == 831,
            '图及箭头数')
    grouped = [d['标签'] for d in data['diagrams'] if d['标签']]
    require([(tag,k) for tag,k in Counter(grouped).items() if k>1] == [('22.2.5.1',2)],'共用图号')
    require(list(dict.fromkeys(grouped)) ==
            [e['式号'] for e in data['equations'] if e['形式'] == '带号图'], '带号图')
    intervals, authors = [], []
    for m in FOOT.finditer(v):
        n, kind = page(m.start()), m[1]
        t = group(v, m.end())
        label = ''
        end = m.end()+len(t)+1
        if kind == 'cmt':
            label = t
            require(v[end] == '{', label)
            t = group(v, end+1)
            end += len(t)+2
        intervals.append((m.start(),end))
        if kind in ('orig','origfootnote','footnotetext'):
            nature = '初印原注'
            authors.append(n)
        elif re.search(r'作者(?:后出)?勘误|清单三|《勘误与增补', t):
            nature = '含后出校改或引据'
        elif kind == 'NewNote':
            nature = '卷末编排说明'
        elif label:
            nature = '具号校记'
        else:
            nature = '译注'
        data['footnotes'].append(row(n, 注序=len(intervals), 宏=kind, 编号=label, 类别=nature,
               注首=summary(t,29), 源码指纹=text_hash(t)))
    require(authors == [4,4,24,31,68,109,216,221] and v.count(r'\footnotemark') == 2,
            ('初印原注', authors))
    for m in re.finditer(r'\\(?:textbf|emph|textit)\{(?=(?:译者|作者后出))',v):
        if any(a<m.start()<b for a,b in intervals):
            continue
        t = group(v,m.end())
        data['notes'].append(row(page(m.start()), 序次=len(data['notes'])+1, 注题=summary(t,94),
                 题注状态='待外审' if '待外审' in t else '见校记', 源码指纹=text_hash(t)))
    for i, t in sections.items():
        counts = [sum(x['文件页'] == i for x in data[k]) for k in
                  ('items', 'display', 'equations', 'diagrams', 'footnotes','notes')]
        data['pages'].append(row(i, 页标=anchor(i), 条首数=counts[0], 行内定界符对数=inline[i],
            行间式起数=counts[1], 带号式数=counts[2], 图数=counts[3], 注数=counts[4],
            另列注题数=counts[5], 源码指纹=text_hash(t)))
    return backmatter(book, data, sections, heads, entries, refs, local, bound)


def summary(t, limit):
    s = ' '.join(LINK.sub('', t).split())
    if s.startswith(('=', '+', '-', '@')):
        s = '原文 ' + s
    return s[:limit] + ('…' if len(s)>limit else '')


def backmatter(book, data, sections, heads, entries, refs, local, bound):
    for s in sections[250].splitlines():
        m = re.search(r'\\hypertarget\{(bib:IV\.1:(\d+))\}\{\}',s)
        if m:
            data['bibliography'].append(row(250, 原号=m[2], 目标=m[1], 本册引用数=len(refs.get(m[1],[])),
                 条目=summary(s[m.end():],300), 源码指纹=text_hash(s)))
    require([x['原号'] for x in data['bibliography']] == ['30','31','32'], '续书目')
    idx, contents = data['indices'], data['contents']
    for i, count in enumerate([35,9,39,48,17,28,31,21],251):
        lines = [s for s in sections[i].splitlines() if ' & ' in s and not s.startswith(r'\toprule')]
        require(len(lines) == count, (i,'索引或原目录行数'))
        for line in lines:
            require(line.endswith(r'\\'), (i,'表行未闭合'))
            cells = [s.strip() for s in line[:-2].split(' & ')]
            keys = re.findall(r'\\hyperlink\{([^{}]+)\}',line)
            if i <= 255:
                nums = [k.rsplit(':',1)[-1] for k in keys]
                require(keys and all(k in local for k in keys), (i,keys))
                idx.append(row(i, 逐行序号=len(idx)+1, 表名='记号' if i<=252 else '术语',
                    原项=summary(cells[0],220), 中文=summary(cells[1],220) if i>252 else '',
                    条号=' '.join(nums), 条首原印页=' '.join(printed(entries[z]) for z in nums),
                    目标=' '.join(keys), 源码指纹=text_hash(line)))
            else:
                dest = int(keys[-1].rsplit(':',1)[-1])
                require(cells[2] == r'\hyperlink{orig:IV.1:%d}{%d}' % (dest,dest), (i, '原目录页码'))
                title = keys[0] if len(keys)==2 else ''
                if title:
                    require(heads[title]+1 == dest, (i, title, dest, heads[title]))
                contents.append(row(i, 逐行序号=len(contents)+1, 章节=summary(cells[0],40),
                     标题=summary(cells[1],220), 起页=dest, 题标=title, 页标=keys[-1], 源码指纹=text_hash(line)))
    require(len(idx) == 148 and sum(len(x['目标'].split()) for x in idx) == 152, '索引条号')
    require(len(contents) == 80 and [x['题标'] for x in contents if x['题标']] == list(heads), '原目录题序')
    require('1963 年 3 月 15 日收稿' in sections[258], '收稿日期')
    for m in re.finditer(r'\\hypertarget\{(err3a:0iv:[\d.]+|err3b:(?:[5-9]|1[0-6]))\}\{\}',book):
        key = m[1]
        pages = re.findall(r'\\hypertarget\{orig:IV4:(\d+)\}',book[:m.start()])
        require(pages and key in refs, key)
        data['errata'].append(dict(第四分册原印页=pages[-1], 部分=key[4].upper(),
              目标=key, 第一分册引见页=' '.join(printed(n) for n,_,_ in refs[key])))
    require(Counter(x['第四分册原印页'] for x in data['errata']) == {'345':10,'346':3,'347':8,'348':4}
            and sum(len(refs[row['目标']]) for row in data['errata']) == 33, '清单三')
    return data, local, bound



DIGESTS = {
    "pages": "6e1205ac940fa0e47e00f35abbe124cc6347428c565232445b81eef80698a1fe",
    "items": "15af21a6af94f9be4131f1cf6d7d5ffa110ba5ad296819000366ead27d15931e",
    "headings": "b2c17f38cf87451bcc2a2b9465a3138e796a2ebf51265731957abd19028d23e0",
    "display": "4b79600a03075390af1f102d086d08fe718ebb67fd6f7cde906d9aa662e3d5b9",
    "equations": "978c5ed9551028f4ad5404337818aead58d979ad0c9dae77c14e5fd40f463d13",
    "diagrams": "e30a132bccae916eebba2e5e9cc736fd972754ed434895f577276b677187f84b",
    "footnotes": "476cbfa0fe2291b57f7b87e05a203e1c2d557f6618d63991bb1ab6f8420a8f27",
    "notes": "1f70390cc0f06935f0f1618930a9b2badda6f8a68f93364e2b4a7b8abbb66361",
    "bibliography": "53bb33621364bd57f0997922566f252adc6807f31aac21d4d4c8e1e6176dec32",
    "indices": "7143b0b572243226d76eb7abfa7f934f4ed264cafd7368087df25ed00ae709c6",
    "contents": "b97c9aff9451a0d9eaea0df7baa925507a18fdfb58c49ce86c519e0b39a96b71",
    "errata": "d137775411e38894df04498eea4087fe0228589a6561318783f4a7106c894969",
    "references": "f75da020f0fcca2f96b6919fb1bed87384c71788e318ad737ed15a601f62c924",
    "reading": "3d3cb83b48bd0842e0369dda6ebe4b827326343a5d5ab0e57e2767476dda8838",
    "proofs": "cd1b2adf29ddb75072ddd339046477080de58a0ec2881300a4d58362898a9ab3",
    "scans": "a719dea51f47795ca5cbb718206f0c3c29323b3e35848d888ad79a47077bcdf3",
    "sources": "96e75ee0663e5a851f26d7e49a159d8cc44c748f522141defa9074debba65f1a"
}

def source_page(name, num):
    if name == 'EGAI.pdf' and num == 213:
        return '未标'
    if name == 'EGAIV.2.pdf':
        return str(num+3)
    return printed(num)


def pixels(path, first, last):
    """对读灰度页像，输出每面的尺寸、直方图摘记及像素摘要。"""
    args = ['pdftoppm', '-gray', '-scale-to', '1550', '-f', str(first), '-l', str(last), str(path)]
    with subprocess.Popen(args, stdout=subprocess.PIPE) as process:
        stream = process.stdout
        def line():
            s = stream.readline()
            while s.startswith(b'#'):
                s = stream.readline()
            return s.strip()
        for num in range(first, last + 1):
            require(line() == b'P5', (num, 'PGM 文件头'))
            width, height = map(int, line().split())
            require(max(width, height) == 1550 and line() == b'255', (num, '图像规格'))
            data = stream.read(width*height)
            require(len(data) == width*height and min(data) < 128, (num, '页像残缺或空白'))
            yield dict(底本=path.name, 文件页=num, 原印页=source_page(path.name, num), 宽=width, 高=height,
                       灰度小于128的像素=sum(data.translate(BLACK)), 像素摘要=hashlib.sha256(data).hexdigest())
        require(not stream.read(1) and process.wait() == 0, '页像导出异常')


def rows(name):
    with (ROOT/(name+'.csv')).open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def summary_check():
    names = set(TABLES) | {'sources','scans','reading','proofs'}
    require(set(DIGESTS)==names, '表清单不符')
    for name, h in DIGESTS.items():
        require(hashlib.sha256(read(ROOT/(name+'.csv')).encode()).hexdigest() == h, '表指纹 ' + name)
    review = rows('reading')
    require([r['页标'] for r in review] == [anchor(n) for n in range(1,259)], '核页次序')
    proofs = rows('proofs')
    require(len(review) == 258 and len(proofs) == 135, '校样数或核页数')
    require([p['批次'] for p in proofs] == ['R'+str(n) for n in range(833,1370,4)], '校样次序')
    require(sum(int(p['校样页数']) for p in proofs)==537, '校样总页数')
    for r in review:
        for rev in r['校读批次'].split('+'):
            require(any(p['批次']==rev and r['文件页'] in p['核读文件页'].split()
                        for p in proofs), (rev, r['文件页'], '未登记'))
    tag_set = set()
    for p in proofs:
        for entry in p['式号及校样页'].split():
            tag, pos = entry.split('/')
            require(tag not in tag_set and 1<=int(pos)<=int(p['校样页数']), (p['批次'],entry))
            tag_set.add(tag)
    require(tag_set == {r['式号'] for r in rows('equations')}, '校样式号不齐')
    print('17 份表的指纹及 258 面核读登记相符。')


def check_proofs(folder):
    index = {}
    for info in rows('proofs'):
        path = folder/(info['批次'].lower()+'.pdf')
        p = subprocess.run(['pdftotext','-layout','-enc','UTF-8',str(path),'-'],
                           stdout=subprocess.PIPE, check=True)
        pages = p.stdout.decode('utf8').split('\f')
        if pages and not pages[-1].strip():
            pages.pop()
        require(all(q.strip() for q in pages), (path.name, '出现空白页或不可提取的页'))
        require(len(pages)==int(info['校样页数']), (path.name,'校样页数'))
        for item in info['式号及校样页'].split():
            k,pn = item.split('/')
            pos = [n for n,t in enumerate(pages,1) for s in t.splitlines() if s.rstrip().endswith('('+k+')')]
            require(pos==[int(pn)], (path.name,k,pos))
            index[k] = info['批次']
    require(len(index)==310, '带号式的校样定位')
    print('135 批独立校样，537 页，310 个带号式的校样页均已复现。')


def verify(book, strict=False, sources=None, check_pixels=False):
    summary_check()
    data, local, bound = audit(read(book))
    changes = []
    for name in TABLES:
        expected = rows(name)
        if name == 'references' and not bound:
            expected = [r for r in expected if r['范围'] != '跨卷']
        live = data[name]
        require(len(expected) == len(live), (name, len(expected), len(live)))
        for j,(a,b) in enumerate(zip(expected,live),2):
            for k,v in b.items():
                if a.get(k) != str(v):
                    if k in ('引文指纹','源码指纹'):
                        changes.append((name,j,k))
                    else:
                        raise ValueError((name,j,k,a.get(k),str(v)))
            if name == 'references':
                require((a['范围']=='本册') == (a['目标'] in local), (name,j,'本册目标'))
    if changes:
        print('请重新对读', changes[:30], '共',len(changes),'项。')
        require(not strict,'严格核对不接受未经复核的改文')
    if check_pixels:
        require(sources is not None,'须指定底本目录')
    if sources:
        captures = []
        for r in rows('sources'):
            path = sources/r['底本']
            h = hashlib.sha256()
            with path.open('rb') as stream:
                for part in iter(lambda:stream.read(1<<20),b''):
                    h.update(part)
            require(h.hexdigest() == r['整件摘要'], path.name + ' 指纹')
            if check_pixels:
                captures.extend(pixels(path,int(r['起文件页']),int(r['迄文件页'])))
        print('四份法文底本的整件指纹相符。')
        if check_pixels:
            saved = rows('scans')
            require(len(captures) == len(saved) == 267, '页像数')
            for a,b in zip(captures,saved):
                for k,v in a.items():
                    require(str(v)==b.get(k),(a['底本'],a['文件页'],k,'请核渲染器版本及该页影像'))
            print('267 面灰度图的尺寸、深色像素数和像素指纹相符。')
    print('合订稿' if bound else '第四卷','第一分册结构及链接核对通过。条目 633，行间式 1356，',
          '带号式 310，图 118，箭头 831，注 864，初印原注 8，清单三 25 项，引文',
          sum(v['次数'] for v in data['references']))


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('book',type=Path,help='合订或分卷排印稿，或本版未调整行距的原始合并稿')
    p.add_argument('--strict',action='store_true',help='把正文和引文的指纹变化视为核验失败')
    p.add_argument('--sources',type=Path,help='所用 PDF 底本所在目录')
    p.add_argument('--pixels',action='store_true',help='另用 pdftoppm 26.11.0 逐面复现灰度图')
    p.add_argument('--proofs',type=Path,help='另用 pdftotext 核对已发布校样的页数和式号位置')
    opt = p.parse_args()
    verify(opt.book, opt.strict, opt.sources, opt.pixels)
    if opt.proofs:
        check_proofs(opt.proofs)
