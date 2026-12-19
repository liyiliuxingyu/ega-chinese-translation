"""IV.2, 2.6.1–2.6.4."""
import re
from delta import apply


def revise(book):
    s = apply(book, 'r306')
    a = s.index('% begin r306')
    part = s[a:s.index('% end r306', a)]
    assert re.findall(r'\\ega[ps]\{([.\d]+)\}', part) == ['2.6.1', '2.6.2', '2.6.3', '2.6.4']
    assert part.count(r'\begin{tikzcd}') == part.count(r'\end{tikzcd}') == 0
    assert part.count(r'\arrow[') == 0
    assert re.findall(r'\\tag\{([.\d]+)\}', part) == []
    assert re.findall(r'\\hypertarget\{orig:IV\.2:(\d+)\}', part) == ['28', '29']
    for n in re.findall(r'\\hyperref\[([^\]]+)\]', part):
        assert s.count(r'\label{'+n+'}') == 1, n
    scopes = {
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
    a = book.index('% begin r306')
    body = book[a:book.index('% end r306', a)].strip()
    body = body.replace(r'\begin{enumerate}[label=(\roman*)]',r'\begin{enumerate}[label=(\roman*),nosep]',1)
    body = body.replace(r'\egas{2.6.2}',r'\newpage\egas{2.6.2}')
    body = body.replace(r'\egas{2.6.3}',r'\newpage\egas{2.6.3}')
    body = body.replace(r'\hypertarget{orig:IV.2:29}',r'\newpage\hypertarget{orig:IV.2:29}')
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m:m[0]+r'\hypertarget{r306:four:'+(m[1] or m[2])+'}{}', body)
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\renewcommand{\newscope}{IV-2}
\setcounter{chapter}{4}
\setcounter{section}{2}
\setcounter{subsection}{5}
\markboth{第四卷第二分册}{基变换与平坦性}
\source{第四卷第二分册，文件第 24 至 26 页，原印第 27 至 29 页}
"""+body.replace(r'\hyperlink{new:IV-2:',r'\hyperlink{r306:four:')+'\n'
