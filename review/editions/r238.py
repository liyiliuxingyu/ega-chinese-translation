"""EGA III.2, list 2 B, items 3 through 13."""
import re
from delta import apply


def revise(book):
    s = apply(book, 'r238')
    i = s.index('% begin r238')
    part = s[i:s.index('% end r238', i)]
    assert re.findall(r'\\errIII\{(\d+)\}', part) == [str(n) for n in range(3,14)]
    assert part.count(r'\hypertarget{orig:III.2:88}{}') == 1
    assert part.count(r'\hypertarget{add:1:5.1.11}{}') == 1
    assert part.count(r'\cmt{C3-A02}') == 1
    for n in range(3,14):
        assert r'\hyperlink{errIII:'+str(n)+'}' in s[:i], n
    scopes = {
        '0': ('% BEGIN text/introduction.tex', '% BEGIN text/ch0_08_13.tex'),
        '1': ('% BEGIN text/ch1.tex', '% END text/ch1.tex'),
    }
    for key in re.findall(r'\\hyperlink\{([^}]+)\}', part):
        if key.startswith('para:'):
            _, chapter, n = key.split(':')
            a, b = scopes[chapter]
            assert re.search(r'\\ega(?:par|statement)\{'+re.escape(n)+r'\}', s[s.index(a):s.index(b)]), key
        elif key == 'errata:I:1.8.1':
            assert r'\erritem{1.8.1}' in s
        else:
            assert s.count(r'\hypertarget{'+key+'}{}') == 1, key
    for k in re.findall(r'\\hyperref\[([^\]]+)\]', part):
        assert s.count(r'\label{'+k+'}') == 1, k
    return s


def reader(book):
    i = book.index('% begin r238')
    body = book[i:book.index('% end r238', i)].strip()+'\n'
    macro = next(l for l in book.splitlines() if l.startswith(r'\newcommand{\errIII}'))
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\setcounter{chapter}{3}
\markboth{第三卷第二分册}{勘误与增补（清单二）}
\source{第三卷第二分册，文件第 86 至 87 页，本册第 87 至 88 页，连续页码 219 至 220}
\section*{B．正文修改（续）}
"""+macro+'\n'+body
