"""第四卷第二分册原目录"""
from collections import Counter
import re
from delta import apply


def revise(book):
    s = apply(book, 'r574')
    start = s.index('% begin r574')
    part = s[start:s.index('% end r574', start)]
    assert re.findall(r'\\hypertarget\{orig:IV\.2:(\d+)\}', part) == ['229', '230', '231']
    ht = Counter(re.findall(r'\\hypertarget\{([^{}]+)\}', s))
    for scope, group in re.findall(
            r'\\renewcommand\{\\newscope\}\{([\w-]+)\}([\s\S]*?)(?=\\renewcommand\{\\newscope\}|\Z)', s):
        for n in re.findall(r'\\ega[ps]\{([\d.]+)\}', group):
            ht['new:'+scope+':'+n] += 1
    for key in re.findall(r'\\hyper(?:link|target)\{([^{}]+)\}', part):
        assert ht[key] == 1, (key, ht[key])
    for key in re.findall(r'\\hyperref\[([^\]]+)\]', part):
        assert s.count(r'\label{'+key+'}') == 1, key
    pgpat = r'\\hypertarget\{orig:IV\.2:(\d+)\}'
    assert list(map(int, re.findall(pgpat, s))) == list(range(5,232))
    assert s.count(r'\hypertarget{leaf:IV.2:1}{}') == 1
    lines = [row for row in part.splitlines() if r'\hyperlink{orig:IV.2:' in row]
    assert len(lines) == 68
    nums=[]
    for row in lines:
        page = re.search(r'orig:IV\.2:(\d+)\}\{(\d+)\}',row)
        assert page[1]==page[2], row
        nums.append(int(page[1]))
        heading = re.search(r'heading:IV:([\d.]+)\}\{(.*)\} & ',row)
        if heading:
            anchor = r'\hypertarget{heading:IV:'+heading[1]+'}{}'
            i = s.index(anchor)
            assert s[:i].endswith('section{'+heading[2]+'}'), row
            j = s.index('\n',s.index('\n',i)+1)
            assert page[1]==re.findall(pgpat,s[:j])[-1], row
    assert part.count(r'\hyperlink{heading:IV:') == 64
    assert nums == [5,5,5,9,14,19,22,27,29,33,36,36,40,43,46,52,52,54,58,59,61,68,
                    75,80,84,86,86,90,92,93,94,97,103,107,109,114,122,126,131,
                    134,135,137,138,141,143,145,145,150,153,155,158,163,168,169,176,
                    182,183,187,192,198,203,208,212,214,218,224,225,226]
    return s


def reader(book):
    a = book.index('% begin r574')
    body = book[a:book.index('% end r574', a)].strip()
    body = re.sub(r'\\hyperlink\{heading:IV:[\d.]+\}\{(.*)\} & ',r'\1 & ',body)
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\widowpenalty=10000\clubpenalty=10000
\setcounter{chapter}{4}
\markboth{第四卷第二分册原目录}{第四卷第二分册原目录}
"""+body+'\n'
