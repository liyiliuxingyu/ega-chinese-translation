"""IV.2, 5.1.1–5.1.13."""
import re
from delta import apply


def revise(book):
    s = apply(book, 'r390')
    a = s.index('% begin r390')
    part = s[a:s.index('% end r390', a)]
    assert re.findall(r'\\ega[ps]\{([.\d]+)\}', part) == ['5.1.1', '5.1.1.4', '5.1.1.5', '5.1.1.6', '5.1.2', '5.1.3', '5.1.4', '5.1.5', '5.1.6', '5.1.7', '5.1.8', '5.1.9', '5.1.10', '5.1.10.1', '5.1.11', '5.1.12', '5.1.13']
    assert part.count(r'\begin{tikzcd}') == part.count(r'\end{tikzcd}') == 0
    assert part.count(r'\arrow[') == 0
    assert re.findall(r'\\tag\{([.\d]+)\}', part) == ['5.1.1.1', '5.1.1.2', '5.1.1.3', '5.1.2.1', '5.1.3.1', '5.1.3.2', '5.1.4.1', '5.1.4.2', '5.1.9.1', '5.1.12.1', '5.1.12.2', '5.1.12.3', '5.1.13.1']
    assert re.findall(r'\\hypertarget\{orig:IV\.2:(\d+)\}', part) == ['87', '88', '89']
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
    return s


def reader(book):
    a = book.index('% begin r390')
    body = book[a:book.index('% end r390', a)].strip()
    body = body.replace(r'\egas{5.1.8}',r'\Needspace{11\baselineskip}\egas{5.1.8}')
    body = body.replace(r'称支集 $\Supp',r'\Needspace{9\baselineskip}称支集 $\Supp')
    body = r'\widowpenalty=10000\clubpenalty=10000'+'\n'+body
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m:m[0]+r'\hypertarget{r390:four:'+(m[1] or m[2])+'}{}', body)
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\renewcommand{\newscope}{IV-5}
\setcounter{chapter}{4}
\setcounter{section}{4}
\setcounter{subsection}{0}
\markboth{第四卷第二分册}{局部诺特预概形的维数、深度与正则性}
\source{第四卷第二分册，文件第 83 至 86 页，原印第 86 至 89 页}
"""+body.replace(r'\hyperlink{new:IV-5:',r'\hyperlink{r390:four:')+'\n'
