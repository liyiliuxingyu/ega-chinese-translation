"""EGA III.2, list 2 B, items 14 through 21."""
import re
from delta import apply


def revise(book):
    s = apply(book, 'r242')
    i = s.index('% begin r242')
    part = s[i:s.index('% end r242', i)]
    assert re.findall(r'\\errIII\{(\d+)\}', part) == [str(n) for n in range(14,22)]
    assert part.count(r'\hypertarget{orig:III.2:89}{}') == 1
    assert part.count(r'\mathbf V_S^n') == 3
    for n in range(14,22):
        assert r'\hyperlink{errIII:'+str(n)+'}' in s[:i], n
    scopes = {
        '1': ('% BEGIN text/ch1.tex', '% END text/ch1.tex'),
        '2': ('% BEGIN text/ch2.tex', '% END text/ch2.tex'),
    }
    for key in re.findall(r'\\hyperlink\{([^}]+)\}', part):
        if key.startswith('para:'):
            _, chapter, n = key.split(':')
            a, b = scopes[chapter]
            assert re.search(r'\\ega(?:par|statement)\{'+re.escape(n)+r'\}', s[s.index(a):s.index(b)]), key
        else:
            assert key == 'new:IV-1:1.7.18' and key in s[:i]
    return s


def reader(book):
    i = book.index('% begin r242')
    body = book[i:book.index('% end r242', i)].strip()+'\n'
    macro = next(l for l in book.splitlines() if l.startswith(r'\newcommand{\errIII}'))
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\setcounter{chapter}{3}
\markboth{第三卷第二分册}{勘误与增补（清单二）}
\source{第三卷第二分册，文件第 87 至 88 页，本册第 88 至 89 页，连续页码 220 至 221}
\section*{B．正文修改（续）}
"""+macro+'\n'+body
