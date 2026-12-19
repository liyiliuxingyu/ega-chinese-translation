"""IV.2, 7.1.7–7.1.13."""
import re
from delta import apply


def revise(book):
    s = apply(book, 'r502')
    a = s.index('% begin r502')
    part = s[a:s.index('% end r502', a)]
    assert re.findall(r'\\ega[ps]\{([.\d]+)\}', part) == ['7.1.7', '7.1.8', '7.1.9', '7.1.10', '7.1.11', '7.1.12', '7.1.13']
    assert part.count(r'\begin{tikzcd}') == part.count(r'\end{tikzcd}') == 0
    assert part.count(r'\arrow[') == 0
    assert re.findall(r'\\tag\{([.\d]+)\}', part) == []
    assert re.findall(r'\\hypertarget\{orig:IV\.2:(\d+)\}', part) == ['186', '187']
    for n in re.findall(r'\\hyperref\[([^\]]+)\]', part):
        assert s.count(r'\label{'+n+'}') == 1, n
    scopes = {
        '0': ('% BEGIN text/introduction.tex', '% BEGIN text/ch0_08_13.tex'),
    }
    section = s[s.index(r'\renewcommand{\newscope}{IV-7}'):s.index(r'\renewcommand{\newscope}{IV-8}')]
    for key in re.findall(r'\\hyperlink\{([^}]+)\}', part):
        if key.startswith('para:'):
            _, chapter, n = key.split(':')
            x, y = scopes[chapter]
            assert re.search(r'\\ega(?:par|statement)\{'+re.escape(n)+r'\}', s[s.index(x):s.index(y)]), key
        elif key.startswith('new:0-IV:'):
            i = s.index(r'\renewcommand{\newscope}{0-IV}')
            j = s.index(r'\renewcommand{\newscope}{IV-1}', i)
            assert re.search(r'\\ega[ps]\{'+re.escape(key.split(':')[-1])+r'\}', s[i:j]), key
        elif key.startswith('new:IV-7:'):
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
    assert part.count('译者补证') == 1
    assert part.count(r'\hyperlink{flat:0:10.2.3}') == 2
    assert s.count(r'\hyperlink{tr:IV-7:5.6.11}') == s.count(r'\hypertarget{tr:IV-7:5.6.11}') == 1
    return s


def reader(book):
    a = book.index('% begin r502')
    body = book[a:book.index('% end r502', a)].strip()
    body = r'\widowpenalty=10000\displaywidowpenalty=10000\clubpenalty=10000'+'\n'+body
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m:m[0]+r'\hypertarget{r502:four:'+(m[1] or m[2])+'}{}', body)
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\renewcommand{\newscope}{IV-7}
\setcounter{chapter}{4}
\setcounter{section}{7}
\setcounter{subsection}{1}
\markboth{第四卷第二分册}{诺特局部环与其完备化的关系。卓越环}
\source{第四卷第二分册，文件第 182 至 184 页，原印第 185 至 187 页}
"""+body.replace(r'\hyperlink{new:IV-7:',r'\hyperlink{r502:four:')+'\n'
