"""IV.2, 6.1.1–6.2.4."""
import re
from delta import apply


def revise(book):
    s = apply(book, 'r442')
    a = s.index('% begin r442')
    part = s[a:s.index('% end r442', a)]
    assert re.findall(r'\\ega[ps]\{([.\d]+)\}', part) == ['6.1.1', '6.1.2', '6.1.3', '6.1.4', '6.1.5', '6.2.1', '6.2.2', '6.2.3', '6.2.4']
    assert part.count(r'\begin{tikzcd}') == part.count(r'\end{tikzcd}') == 0
    assert part.count(r'\arrow[') == 0
    assert re.findall(r'\\tag\{([.\d]+)\}', part) == ['6.1.1.1', '6.1.2.1', '6.1.4.1', '6.2.1.1', '6.2.1.2', '6.2.3.1', '6.2.4.1']
    assert re.findall(r'\\hypertarget\{orig:IV\.2:(\d+)\}', part) == ['135', '136', '137', '138']
    for n in re.findall(r'\\hyperref\[([^\]]+)\]', part):
        assert s.count(r'\label{'+n+'}') == 1, n
    scopes = {
        '0': ('% BEGIN text/introduction.tex', '% BEGIN text/ch0_08_13.tex'),
    }
    section = s[s.index(r'\renewcommand{\newscope}{IV-6}'):s.index(r'\renewcommand{\newscope}{IV-7}')]
    for key in re.findall(r'\\hyperlink\{([^}]+)\}', part):
        if key.startswith('para:'):
            _, chapter, n = key.split(':')
            x, y = scopes[chapter]
            assert re.search(r'\\ega(?:par|statement)\{'+re.escape(n)+r'\}', s[s.index(x):s.index(y)]), key
        elif key.startswith('new:0-IV:'):
            i = s.index(r'\renewcommand{\newscope}{0-IV}')
            j = s.index(r'\renewcommand{\newscope}{IV-1}', i)
            assert re.search(r'\\ega[ps]\{'+re.escape(key.split(':')[-1])+r'\}', s[i:j]), key
        elif key.startswith('new:IV-6:'):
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
    assert part.count('译者补证') == 4
    assert part.count('译者反例') == 1
    assert part.count(r'\hyperlink{flat:0:10.2.2}') == 1
    assert part.count(r'\hyperlink{err3b:22}') == 1
    return s


def reader(book):
    a = book.index('% begin r442')
    body = book[a:book.index('% end r442', a)].strip()
    body = r'\widowpenalty=10000\displaywidowpenalty=10000\clubpenalty=10000'+'\n'+body
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m:m[0]+r'\hypertarget{r442:four:'+(m[1] or m[2])+'}{}', body)
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\renewcommand{\newscope}{IV-6}
\setcounter{chapter}{4}
\setcounter{section}{5}
\setcounter{subsection}{0}
\markboth{第四卷第二分册}{局部诺特预概形的平坦态射}
\source{第四卷第二分册，文件第 131 至 135 页，原印第 134 至 138 页}
"""+body.replace(r'\hyperlink{new:IV-6:',r'\hyperlink{r442:four:')+'\n'
