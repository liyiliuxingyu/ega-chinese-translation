"""EGA III.2, list 2 B, items 29 and 30, with links from chapter I."""
import re
from delta import apply


def revise(book):
    s = apply(book, 'r250')
    i = s.index('% begin r250')
    part = s[i:s.index('% end r250', i)]
    assert re.findall(r'\\errIII\{(\d+)\}', s) == [str(n) for n in range(1,31)]
    assert part.count(r'\hypertarget{orig:III.2:91}{}') == 1
    assert part.count(r'\hypertarget{add:1:9.3.5}{}') == 1
    ch = s[s.index('% BEGIN text/ch1.tex'):s.index('% END text/ch1.tex')]
    assert r'\egastatement{9.3.5}{推论}' in ch
    for n in range(1,31):
        assert r'\hyperlink{errIII:'+str(n)+'}' in s[:i], n
    for key in re.findall(r'\\hyperlink\{([^}]+)\}', part):
        _, chapter, n = key.split(':')
        assert chapter == '1'
        assert re.search(r'\\ega(?:par|statement)\{'+re.escape(n)+r'\}', ch), key
    orig = re.findall(r'\\hypertarget\{orig:III\.2:(\d+)\}', s)
    leaves = re.findall(r'\\hypertarget\{leaf:III\.2:(\d+)\}', s)
    assert sorted(map(int, orig)) == list(range(5,92))
    assert sorted(map(int, leaves)) == [1,2,3]
    return s


def reader(book):
    i = book.index('% begin r250')
    body = book[i:book.index('% end r250', i)].strip()+'\n'
    macro = next(l for l in book.splitlines() if l.startswith(r'\newcommand{\errIII}'))
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\setcounter{chapter}{3}
\markboth{第三卷第二分册}{勘误与增补（清单二）}
\source{第三卷第二分册，文件第 89 至 90 页，本册第 90 至 91 页，连续页码 222 至 223}
\par\smallskip\noindent\textbf{B．正文修改（续完）}\par\smallskip
"""+macro+'\n'+body
