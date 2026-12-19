"""IV.2, 4.3.1–4.4.6."""
import re
from delta import apply


def revise(book):
    s = apply(book, 'r354')
    a = s.index('% begin r354')
    part = s[a:s.index('% end r354', a)]
    assert re.findall(r'\\ega[ps]\{([.\d]+)\}', part) == ['4.3.1', '4.3.2', '4.3.3', '4.3.4', '4.3.5', '4.3.6', '4.3.7', '4.3.8', '4.3.9', '4.4.1', '4.4.2', '4.4.3', '4.4.4', '4.4.5', '4.4.6']
    assert part.count(r'\begin{tikzcd}') == part.count(r'\end{tikzcd}') == 0
    assert part.count(r'\arrow[') == 0
    assert re.findall(r'\\tag\{([.\d]+)\}', part) == []
    assert re.findall(r'\\hypertarget\{orig:IV\.2:(\d+)\}', part) == ['58', '59', '60', '61']
    for n in re.findall(r'\\hyperref\[([^\]]+)\]', part):
        assert s.count(r'\label{'+n+'}') == 1, n
    scopes = {
        '1': ('% BEGIN text/ch1.tex', '% END text/ch1.tex'),
        '2': ('% BEGIN text/ch2.tex', '% END text/ch2.tex'),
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
    a = book.index('% begin r354')
    body = book[a:book.index('% end r354', a)].strip()
    body = r'\widowpenalty=10000\clubpenalty=10000'+'\n'+body
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m:m[0]+r'\hypertarget{r354:four:'+(m[1] or m[2])+'}{}', body)
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\renewcommand{\newscope}{IV-4}
\setcounter{chapter}{4}
\setcounter{section}{4}
\setcounter{subsection}{2}
\markboth{第四卷第二分册}{代数预概形的基域变换}
\source{第四卷第二分册，文件第 55 至 58 页，原印第 58 至 61 页}
"""+body.replace(r'\hyperlink{new:IV-4:',r'\hyperlink{r354:four:')+'\n'
