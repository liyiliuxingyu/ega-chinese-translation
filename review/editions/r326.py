"""IV.2, 3.1.10–3.1.13."""
import re
from delta import apply


def revise(book):
    s = apply(book, 'r326')
    a = s.index('% begin r326')
    part = s[a:s.index('% end r326', a)]
    assert re.findall(r'\\ega[ps]\{([.\d]+)\}', part) == ['3.1.10', '3.1.10.1', '3.1.10.2', '3.1.10.5', '3.1.11', '3.1.12', '3.1.13']
    assert part.count(r'\begin{tikzcd}') == part.count(r'\end{tikzcd}') == 0
    assert part.count(r'\arrow[') == 0
    assert re.findall(r'\\tag\{([.\d]+)\}', part) == ['3.1.10.3', '3.1.10.4']
    assert re.findall(r'\\hypertarget\{orig:IV\.2:(\d+)\}', part) == ['39']
    for n in re.findall(r'\\hyperref\[([^\]]+)\]', part):
        assert s.count(r'\label{'+n+'}') == 1, n
    scopes = {
        '0': ('% BEGIN text/introduction.tex', '% BEGIN text/ch0_08_13.tex'),
        '1': ('% BEGIN text/ch1.tex', '% END text/ch1.tex'),
        '3': ('% BEGIN text/ch3_01_05.tex', '% END text/ch3_01_05.tex'),
    }
    section = s[s.index(r'\renewcommand{\newscope}{IV-3}'):s.index(r'\renewcommand{\newscope}{IV-4}')]
    for key in re.findall(r'\\hyperlink\{([^}]+)\}', part):
        if key.startswith('para:'):
            _, chapter, n = key.split(':')
            x, y = scopes[chapter]
            assert re.search(r'\\ega(?:par|statement)\{'+re.escape(n)+r'\}', s[s.index(x):s.index(y)]), key
        elif key.startswith('new:0-IV:'):
            i = s.index(r'\renewcommand{\newscope}{0-IV}')
            j = s.index(r'\renewcommand{\newscope}{IV-1}', i)
            assert re.search(r'\\ega[ps]\{'+re.escape(key.split(':')[-1])+r'\}', s[i:j]), key
        elif key.startswith('new:IV-3:'):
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
    a = book.index('% begin r326')
    body = book[a:book.index('% end r326', a)].strip()
    body = body.replace(r'\egas{3.1.11}',r'\newpage\egas{3.1.11}')
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m:m[0]+r'\hypertarget{r326:four:'+(m[1] or m[2])+'}{}', body)
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\renewcommand{\newscope}{IV-3}
\setcounter{chapter}{4}
\setcounter{section}{3}
\setcounter{subsection}{1}
\markboth{第四卷第二分册}{相伴素循环与准素分解}
\source{第四卷第二分册，文件第 36 页，原印第 39 页}
"""+body.replace(r'\hyperlink{new:IV-3:',r'\hyperlink{r326:four:')+'\n'
