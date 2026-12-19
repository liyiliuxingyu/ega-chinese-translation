"""IV.2, 4.2.1–4.2.10."""
import re
from delta import apply


def revise(book):
    s = apply(book, 'r350')
    a = s.index('% begin r350')
    part = s[a:s.index('% end r350', a)]
    assert re.findall(r'\\ega[ps]\{([.\d]+)\}', part) == ['4.2.1', '4.2.1.4', '4.2.2', '4.2.3', '4.2.4', '4.2.5', '4.2.6', '4.2.7', '4.2.8', '4.2.9', '4.2.10']
    assert part.count(r'\begin{tikzcd}') == part.count(r'\end{tikzcd}') == 1
    assert part.count(r'\arrow[') == 10
    assert re.findall(r'\\tag\{([.\d]+)\}', part) == ['4.2.1.1', '4.2.1.2', '4.2.1.3', '4.2.1.5']
    assert re.findall(r'\\hypertarget\{orig:IV\.2:(\d+)\}', part) == ['55', '56', '57']
    for n in re.findall(r'\\hyperref\[([^\]]+)\]', part):
        assert s.count(r'\label{'+n+'}') == 1, n
    scopes = {
        '0': ('% BEGIN text/introduction.tex', '% BEGIN text/ch0_08_13.tex'),
        '1': ('% BEGIN text/ch1.tex', '% END text/ch1.tex'),
    }
    section = s[s.index(r'\renewcommand{\newscope}{IV-4}'):s.index(r'\renewcommand{\newscope}{IV-5}')]
    for key in re.findall(r'\\hyperlink\{([^}]+)\}', part):
        if key.startswith('para:'):
            _, chapter, n = key.split(':')
            x, y = scopes[chapter]
            assert re.search(r'\\ega(?:par|statement)\{'+re.escape(n)+r'\}', s[s.index(x):s.index(y)]), key
        elif key.startswith('new:0-IV:'):
            i = s.index(r'\renewcommand{\newscope}{0-IV}')
            j = s.index(r'\renewcommand{\newscope}{IV-1}', i)
            assert re.search(r'\\ega[ps]\{'+re.escape(key.split(':')[-1])+r'\}', s[i:j]), key
        elif key.startswith('new:IV-4:'):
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
    a = book.index('% begin r350')
    body = book[a:book.index('% end r350', a)].strip()
    body = r'\widowpenalty=10000\clubpenalty=10000'+'\n'+body
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m:m[0]+r'\hypertarget{r350:four:'+(m[1] or m[2])+'}{}', body)
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\renewcommand{\newscope}{IV-4}
\setcounter{chapter}{4}
\setcounter{section}{4}
\setcounter{subsection}{1}
\markboth{第四卷第二分册}{代数预概形的基域变换}
\source{第四卷第二分册，文件第 51 至 54 页，原印第 54 至 57 页}
"""+body.replace(r'\hyperlink{new:IV-4:',r'\hyperlink{r350:four:')+'\n'
