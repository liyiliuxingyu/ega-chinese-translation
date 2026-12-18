"""IV.2, 2.2.14–2.2.17."""
import re
from delta import apply


def revise(book):
    s = apply(book, 'r270')
    a = s.index('% begin r270')
    part = s[a:s.index('% end r270', a)]
    assert re.findall(r'\\ega[ps]\{([.\d]+)\}', part) == ['2.2.'+str(n) for n in range(14,18)]
    assert part.count(r'\begin{tikzcd}') == part.count(r'\end{tikzcd}') == 0
    assert part.count(r'\arrow[') == 0
    assert re.findall(r'\\tag\{([.\d]+)\}', part) == []
    assert re.findall(r'\\hypertarget\{orig:IV\.2:(\d+)\}', part) == ['14']
    for n in re.findall(r'\\hyperref\[([^\]]+)\]', part):
        assert s.count(r'\label{'+n+'}') == 1, n
    scopes = {
        '0': ('% BEGIN text/introduction.tex', '% BEGIN text/ch0_08_13.tex'),
        '1': ('% BEGIN text/ch1.tex', '% END text/ch1.tex'),
    }
    section = s[s.index(r'\renewcommand{\newscope}{IV-2}'):s.index(r'\renewcommand{\newscope}{IV-3}')]
    for key in re.findall(r'\\hyperlink\{([^}]+)\}', part):
        if key.startswith('para:'):
            _, chapter, n = key.split(':')
            x, y = scopes[chapter]
            assert re.search(r'\\ega(?:par|statement)\{'+re.escape(n)+r'\}', s[s.index(x):s.index(y)]), key
        elif key.startswith('new:IV-2:'):
            assert re.search(r'\\ega[ps]\{'+re.escape(key.split(':')[-1])+r'\}', section), key
        else:
            assert s.count(r'\hypertarget{'+key+'}{}') == 1, key
    return s


def reader(book):
    a = book.index('% begin r270')
    body = book[a:book.index('% end r270', a)].strip()
    body = body.replace(r'\egas{2.2.17}',r'\newpage\egas{2.2.17}')
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m:m[0]+r'\hypertarget{r270:four:'+(m[1] or m[2])+'}{}', body)
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\renewcommand{\newscope}{IV-2}
\setcounter{chapter}{4}
\setcounter{section}{2}
\setcounter{subsection}{2}
\markboth{第四卷第二分册}{基变换与平坦性}
\source{第四卷第二分册，文件第 10 至 11 页，原印第 13 至 14 页}
\noindent\textbf{2.2　预概形上的忠实平坦模层（续完）}\par
"""+body.replace(r'\hyperlink{new:IV-2:',r'\hyperlink{r270:four:')+'\n'
