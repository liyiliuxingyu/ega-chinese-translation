"""EGA III.2, list 2 B, items 22 through 28."""
import re
from delta import apply


def revise(book):
    s = apply(book, 'r246')
    i = s.index('% begin r246')
    part = s[i:s.index('% end r246', i)]
    assert re.findall(r'\\errIII\{(\d+)\}', part) == [str(n) for n in range(22,29)]
    assert part.count(r'\hypertarget{orig:III.2:90}{}') == 1
    assert part.count(r'\begin{tikzcd}') == part.count(r'\end{tikzcd}') == 1
    assert part.count(r'\arrow[') == 4
    for n in range(22,29):
        assert r'\hyperlink{errIII:'+str(n)+'}' in s[:i], n
    scopes = {
        '1': ('% BEGIN text/ch1.tex', '% END text/ch1.tex'),
        '2': ('% BEGIN text/ch2.tex', '% END text/ch2.tex'),
        '3': ('% BEGIN text/ch3_01_05.tex', '% END text/ch3_01_05.tex'),
    }
    for key in re.findall(r'\\hyperlink\{([^}]+)\}', part):
        if key.startswith('para:'):
            _, chapter, n = key.split(':')
            a, b = scopes[chapter]
            assert re.search(r'\\ega(?:par|statement)\{'+re.escape(n)+r'\}', s[s.index(a):s.index(b)]), key
        elif key == 'new:IV-1:1.7.21':
            assert r'\egap{1.7.21}' in s
        elif key == 'errIII:26':
            assert r'\errIII{26}' in part
        else:
            assert s.count(r'\hypertarget{'+key+'}{}') == 1, key
    return s


def reader(book):
    i = book.index('% begin r246')
    body = book[i:book.index('% end r246', i)].strip()+'\n'
    macro = next(l for l in book.splitlines() if l.startswith(r'\newcommand{\errIII}'))
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\setcounter{chapter}{3}
\markboth{第三卷第二分册}{勘误与增补（清单二）}
\source{第三卷第二分册，文件第 88 至 89 页，本册第 89 至 90 页，连续页码 221 至 222}
\section*{B．正文修改（续）}
"""+macro+'\n'+body
