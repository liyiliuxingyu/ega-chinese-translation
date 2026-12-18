"""IV.2, digital leaf and 2.1.1–2.1.5."""
import re
from delta import apply


def revise(book):
    s = apply(book, 'r254')
    a = s.index('% begin r254')
    part = s[a:s.index('% end r254', a)]
    assert re.findall(r'\\ega[ps]\{([.\d]+)\}', part) == ['2.1.'+str(n) for n in range(1,6)]
    assert part.count(r'\begin{tikzcd}') == part.count(r'\end{tikzcd}') == 1
    assert part.count(r'\arrow[') == 5
    assert r"\wt{M\otimes_B N'}" in part
    assert part.count(r'\hypertarget{leaf:IV.2:1}{}') == 1
    assert re.findall(r'\\hypertarget\{orig:IV\.2:(\d+)\}', part) == ['5','6','7']
    assert s.count(r'\label{eq:III:1.4.15.1}') == 1
    scopes = {
        '0': ('% BEGIN text/introduction.tex', '% BEGIN text/ch0_08_13.tex'),
        '1': ('% BEGIN text/ch1.tex', '% END text/ch1.tex'),
        '3': ('% BEGIN text/ch3_01_05.tex', '% END text/ch3_01_05.tex'),
    }
    for key in re.findall(r'\\hyperlink\{([^}]+)\}', part):
        if key.startswith('para:'):
            _, chapter, n = key.split(':')
            x, y = scopes[chapter]
            assert re.search(r'\\ega(?:par|statement)\{'+re.escape(n)+r'\}', s[s.index(x):s.index(y)]), key
        elif key.startswith('new:IV-2:'):
            assert re.search(r'\\ega[ps]\{'+re.escape(key.split(':')[-1])+r'\}', part), key
        else:
            assert s.count(r'\hypertarget{'+key+'}{}') == 1, key
    return s


def reader(book):
    a = book.index('% begin r254')
    body = book[a:book.index('% end r254', a)].strip()
    body = body.replace(r'\Needspace{8\baselineskip}',r'\newpage')
    body = body.replace(r'\Needspace{13\baselineskip}',r'\newpage')
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m:m[0]+r'\hypertarget{r254:four:'+(m[1] or m[2])+'}{}', body)
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\setcounter{chapter}{4}
\setcounter{section}{1}
\markboth{第四卷第二分册}{基变换与平坦性}
"""+body.replace(r'\hyperlink{new:IV-2:',r'\hyperlink{r254:four:')+'\n'
