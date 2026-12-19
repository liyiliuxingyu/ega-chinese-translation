"""IV.2, 5.9.1–5.9.12."""
import re
from delta import apply


def revise(book):
    s = apply(book, 'r418')
    a = s.index('% begin r418')
    part = s[a:s.index('% end r418', a)]
    assert re.findall(r'\\ega[ps]\{([.\d]+)\}', part) == ['5.9.1', '5.9.2', '5.9.3', '5.9.4', '5.9.5', '5.9.6', '5.9.7', '5.9.8', '5.9.9', '5.9.10', '5.9.11', '5.9.12']
    assert part.count(r'\begin{tikzcd}') == part.count(r'\end{tikzcd}') == 3
    assert part.count(r'\arrow[') == 12
    assert re.findall(r'\\tag\{([.\d]+)\}', part) == ['5.9.1.1', '5.9.1.2', '5.9.1.3', '5.9.3.1', '5.9.4.1', '5.9.6.1', '5.9.7.1', '5.9.8.1']
    assert re.findall(r'\\hypertarget\{orig:IV\.2:(\d+)\}', part) == ['109', '110', '111', '112', '113', '114']
    for n in re.findall(r'\\hyperref\[([^\]]+)\]', part):
        assert s.count(r'\label{'+n+'}') == 1, n
    scopes = {
        '0': ('% BEGIN text/introduction.tex', '% BEGIN text/ch0_08_13.tex'),
        '1': ('% BEGIN text/ch1.tex', '% END text/ch1.tex'),
    }
    section = s[s.index(r'\renewcommand{\newscope}{IV-5}'):s.index(r'\renewcommand{\newscope}{IV-6}')]
    for key in re.findall(r'\\hyperlink\{([^}]+)\}', part):
        if key.startswith('para:'):
            _, chapter, n = key.split(':')
            x, y = scopes[chapter]
            assert re.search(r'\\ega(?:par|statement)\{'+re.escape(n)+r'\}', s[s.index(x):s.index(y)]), key
        elif key.startswith('new:0-IV:'):
            i = s.index(r'\renewcommand{\newscope}{0-IV}')
            j = s.index(r'\renewcommand{\newscope}{IV-1}', i)
            assert re.search(r'\\ega[ps]\{'+re.escape(key.split(':')[-1])+r'\}', s[i:j]), key
        elif key.startswith('new:IV-5:'):
            assert re.search(r'\\ega[ps]\{'+re.escape(key.split(':')[-1])+r'\}', section), key
        elif key.startswith('new:IV-'):
            _, group, n = key.split(':')
            start = s.index(r'\renewcommand{\newscope}{'+group+'}')
            end = s.index(r'\renewcommand{\newscope}', start+1)
            while s.startswith(r'\renewcommand{\newscope}{'+group+'}',end):
                end = s.index(r'\renewcommand{\newscope}',end+1)
            assert re.search(r'\\ega[ps]\{'+re.escape(n)+r'\}', s[start:end]), key
        elif key.startswith('errIII:'):
            assert s.count(r'\errIII{'+key.split(':')[-1]+'}') == 1, key
        else:
            assert s.count(r'\hypertarget{'+key+'}{}') == 1, key
    assert part.count(r'\hyperref[eq:0:4.4.3.2]') == 3
    assert part.count(r'\arrow[u]') == 1
    assert part.count(r'\arrow[d]') == 5
    return s


def reader(book):
    a = book.index('% begin r418')
    body = book[a:book.index('% end r418', a)].strip()
    body = r'\widowpenalty=10000\clubpenalty=10000'+'\n'+body
    body=body.replace(r'\egas{5.9.4}',r'\Needspace{9\baselineskip}\egas{5.9.4}')
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m:m[0]+r'\hypertarget{r418:four:'+(m[1] or m[2])+'}{}', body)
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\renewcommand{\newscope}{IV-5}
\setcounter{chapter}{4}
\setcounter{section}{5}
\setcounter{subsection}{8}
\markboth{第四卷第二分册}{局部诺特预概形的维数、深度与正则性}
\source{第四卷第二分册，文件第 106 至 111 页，原印第 109 至 114 页}
"""+body.replace(r'\hyperlink{new:IV-5:',r'\hyperlink{r418:four:')+'\n'
