"""IV.2, 6.3.1–6.4.3."""
import re
from delta import apply


def revise(book):
    s = apply(book, 'r446')
    a = s.index('% begin r446')
    part = s[a:s.index('% end r446', a)]
    assert re.findall(r'\\ega[ps]\{([.\d]+)\}', part) == ['6.3.1', '6.3.2', '6.3.3', '6.3.4', '6.3.5', '6.3.6', '6.3.7', '6.3.8', '6.4.1', '6.4.2', '6.4.3']
    assert part.count(r'\begin{tikzcd}') == part.count(r'\end{tikzcd}') == 0
    assert part.count(r'\arrow[') == 0
    assert re.findall(r'\\tag\{([.\d]+)\}', part) == ['6.3.1.1', '6.3.2.1', '6.3.4.1', '6.3.4.2']
    assert re.findall(r'\\hypertarget\{orig:IV\.2:(\d+)\}', part) == ['139', '140', '141', '142']
    for n in re.findall(r'\\hyperref\[([^\]]+)\]', part):
        assert s.count(r'\label{'+n+'}') == 1, n
    scopes = {
        '0': ('% BEGIN text/introduction.tex', '% BEGIN text/ch0_08_13.tex'),
        '1': ('% BEGIN text/ch1.tex', '% END text/ch1.tex'),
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
    assert part.count('译者补证') == 1
    assert part.count('译者反例') == 1
    assert part.count(r'\hyperlink{new:IV-12:12.1.6}') == 2
    assert part.count(r'\hyperlink{err3a:iv2:6.3.1}') == 1
    return s


def reader(book):
    a = book.index('% begin r446')
    body = book[a:book.index('% end r446', a)].strip()
    body = r'\widowpenalty=10000\displaywidowpenalty=10000\clubpenalty=10000'+'\n'+body
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m:m[0]+r'\hypertarget{r446:four:'+(m[1] or m[2])+'}{}', body)
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\renewcommand{\newscope}{IV-6}
\setcounter{chapter}{4}
\setcounter{section}{6}
\setcounter{subsection}{2}
\markboth{第四卷第二分册}{局部诺特预概形的平坦态射}
\source{第四卷第二分册，文件第 135 至 139 页，原印第 138 至 142 页}
"""+body.replace(r'\hyperlink{new:IV-6:',r'\hyperlink{r446:four:')+'\n'
