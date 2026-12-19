"""IV.2, 6.10.5–6.10.6."""
import re
from delta import apply


def revise(book):
    s = apply(book, 'r466')
    a = s.index('% begin r466')
    part = s[a:s.index('% end r466', a)]
    assert re.findall(r'\\ega[ps]\{([.\d]+)\}', part) == ['6.10.5', '6.10.6']
    assert part.count(r'\begin{tikzcd}') == part.count(r'\end{tikzcd}') == 0
    assert part.count(r'\arrow[') == 0
    assert re.findall(r'\\tag\{([.\d]+)\}', part) == ['6.10.5.1', '6.10.5.2', '6.10.5.3', '6.10.5.4', '6.10.6.1', '6.10.6.2', '6.10.6.3']
    assert re.findall(r'\\hypertarget\{orig:IV\.2:(\d+)\}', part) == ['157', '158']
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
    assert part.count(r'\hyperlink{new:IV-3:3.4.1.4}') == 1
    return s


def reader(book):
    a = book.index('% begin r466')
    body = book[a:book.index('% end r466', a)].strip()
    body = r'\widowpenalty=10000\displaywidowpenalty=10000\clubpenalty=10000'+'\n'+body
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m:m[0]+r'\hypertarget{r466:four:'+(m[1] or m[2])+'}{}', body)
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\renewcommand{\newscope}{IV-6}
\setcounter{chapter}{4}
\setcounter{section}{6}
\setcounter{subsection}{10}
\markboth{第四卷第二分册}{局部诺特预概形的平坦态射}
\source{第四卷第二分册，文件第 153 至 155 页，原印第 156 至 158 页}
\src{156 至 158}
"""+body.replace(r'\hyperlink{new:IV-6:',r'\hyperlink{r466:four:')+'\n'
