"""EGA III.2, list 2 A for II and III, then B (1) and (2)."""
import re
from delta import apply


def revise(book):
    s = apply(book, 'r234')
    i = s.index('% begin r234')
    part = s[i:s.index('% end r234', i)]
    assert part.count(r'\typo{') == 21
    assert part.count(r'\footnotetext{') == part.count(r'\protect\footnotemark') == 1
    assert part.count(r'\hypertarget{orig:III.2:87}{}') == 1
    assert re.findall(r'\\errIII\{(\d+)\}', part) == ['1', '2']
    assert part.count(r'\cmt{C3-A03}') == 1
    for key in re.findall(r'\\hypertarget\{(err[^}]+)\}', part):
        if '#' in key:
            continue
        assert s.count(r'\hypertarget{'+key+'}{}') == 1
        assert r'\hyperlink{'+key+'}' in s[:i], key
    scopes = {
        '0': ('% BEGIN text/introduction.tex', '% BEGIN text/ch0_08_13.tex'),
        '2': ('% BEGIN text/ch2.tex', '% END text/ch2.tex'),
        '3': ('% BEGIN text/ch3_01_05.tex', '% END text/ch3_01_05.tex'),
    }
    for key in re.findall(r'\\hyperlink\{([^}]+)\}', part):
        if key.startswith('para:'):
            _, chapter, n = key.split(':')
            a, b = scopes[chapter]
            assert re.search(r'\\ega(?:par|statement)\{'+re.escape(n)+r'\}', s[s.index(a):s.index(b)]), key
        else:
            assert s.count(r'\hypertarget{'+key+'}{}') == 1, key
    return s


def reader(book):
    i = book.index('% begin r234')
    body = book[i:book.index('% end r234', i)].strip()+'\n'
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\setcounter{chapter}{3}
\markboth{第三卷第二分册}{勘误与增补（清单二）}
\source{第三卷第二分册，文件第 85 至 86 页，本册第 86 至 87 页，连续页码 218 至 219}
\section*{A．排印错误（续）}
\newcommand{\typo}[2]{\par\smallskip\noindent\textbf{（#1）}\quad #2\par}
"""+body
