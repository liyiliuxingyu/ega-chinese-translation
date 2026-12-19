"""IV.2, 6.11.1–6.11.9."""
import re
from delta import apply


def revise(book):
    s = apply(book, 'r470')
    a = s.index('% begin r470')
    part = s[a:s.index('% end r470', a)]
    assert re.findall(r'\\ega[ps]\{([.\d]+)\}', part) == ['6.11.1', '6.11.2', '6.11.3', '6.11.4', '6.11.5', '6.11.6', '6.11.6.1', '6.11.7', '6.11.8', '6.11.9']
    assert part.count(r'\begin{tikzcd}') == part.count(r'\end{tikzcd}') == 0
    assert part.count(r'\arrow[') == 0
    assert re.findall(r'\\tag\{([.\d]+)\}', part) == ['6.11.2.1', '6.11.2.2', '6.11.5.1', '6.11.8.1']
    assert re.findall(r'\\hypertarget\{orig:IV\.2:(\d+)\}', part) == ['159', '160', '161', '162', '163']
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
    assert part.count(r'\hyperlink{errIII:30}') == 1
    assert part.count('译者补证') == 1
    return s


def reader(book):
    a = book.index('% begin r470')
    body = book[a:book.index('% end r470', a)].strip()
    body = r'\widowpenalty=10000\displaywidowpenalty=10000\clubpenalty=10000'+'\n'+body
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m:m[0]+r'\hypertarget{r470:four:'+(m[1] or m[2])+'}{}', body)
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\renewcommand{\newscope}{IV-6}
\setcounter{chapter}{4}
\setcounter{section}{6}
\setcounter{subsection}{10}
\markboth{第四卷第二分册}{局部诺特预概形的平坦态射}
\source{第四卷第二分册，文件第 155 至 160 页，原印第 158 至 163 页}
"""+body.replace(r'\hyperlink{new:IV-6:',r'\hyperlink{r470:four:')+'\n'
