"""IV.2, 2.5.5–2.5.7."""
import re
from delta import apply


def revise(book):
    s = apply(book, 'r298')
    a = s.index('% begin r298')
    part = s[a:s.index('% end r298', a)]
    assert re.findall(r'\\ega[ps]\{([.\d]+)\}', part) == ['2.5.5', '2.5.5.2', '2.5.5.4', '2.5.6', '2.5.7']
    assert part.count(r'\begin{tikzcd}') == part.count(r'\end{tikzcd}') == 0
    assert part.count(r'\arrow[') == 0
    assert re.findall(r'\\tag\{([.\d]+)\}', part) == ['2.5.5.1', '2.5.5.3']
    assert re.findall(r'\\hypertarget\{orig:IV\.2:(\d+)\}', part) == ['24', '25']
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
        elif key.startswith('new:IV-'):
            _, group, n = key.split(':')
            start = s.index(r'\renewcommand{\newscope}{'+group+'}')
            end = s.index(r'\renewcommand{\newscope}', start+1)
            assert re.search(r'\\ega[ps]\{'+re.escape(n)+r'\}', s[start:end]), key
        elif key.startswith('errIII:'):
            assert s.count(r'\errIII{'+key.split(':')[-1]+'}') == 1, key
        else:
            assert s.count(r'\hypertarget{'+key+'}{}') == 1, key
    return s


def reader(book):
    a = book.index('% begin r298')
    body = book[a:book.index('% end r298', a)].strip()
    body = body.replace(r'\egas{2.5.5.2}',r'\newpage\egas{2.5.5.2}')
    body = body.replace(r'\egas{2.5.6}',r'\newpage\egas{2.5.6}')
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m:m[0]+r'\hypertarget{r298:four:'+(m[1] or m[2])+'}{}', body)
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\renewcommand{\newscope}{IV-2}
\setcounter{chapter}{4}
\setcounter{section}{2}
\setcounter{subsection}{5}
\markboth{第四卷第二分册}{基变换与平坦性}
\source{第四卷第二分册，文件第 20 至 22 页，原印第 23 至 25 页}
"""+body.replace(r'\hyperlink{new:IV-2:',r'\hyperlink{r298:four:')+'\n'
