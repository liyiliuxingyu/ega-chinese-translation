"""IV.2, 4.8.1–4.8.15."""
import re
from delta import apply


def revise(book):
    s = apply(book, 'r382')
    a = s.index('% begin r382')
    part = s[a:s.index('% end r382', a)]
    assert re.findall(r'\\ega[ps]\{([.\d]+)\}', part) == ['4.8.1', '4.8.2', '4.8.3', '4.8.4', '4.8.5', '4.8.6', '4.8.7', '4.8.8', '4.8.9', '4.8.10', '4.8.11', '4.8.12', '4.8.13', '4.8.14', '4.8.15']
    assert part.count(r'\begin{tikzcd}') == part.count(r'\end{tikzcd}') == 0
    assert part.count(r'\arrow[') == 0
    assert re.findall(r'\\tag\{([.\d]+)\}', part) == ['4.8.2.1', '4.8.2.2', '4.8.2.3', '4.8.2.4', '4.8.2.5', '4.8.2.6']
    assert re.findall(r'\\hypertarget\{orig:IV\.2:(\d+)\}', part) == ['81', '82', '83', '84']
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
    a = book.index('% begin r382')
    body = book[a:book.index('% end r382', a)].strip()
    body = body.replace(r'\egas{4.8.6}',r'\Needspace{12\baselineskip}\egas{4.8.6}')
    body = body.replace(r'取 $k=\mathbb Q$',r'\Needspace{10\baselineskip}取 $k=\mathbb Q$')
    body = body.replace(r'\egas{4.8.12}',r'\Needspace{7\baselineskip}\egas{4.8.12}')
    body = body.replace('证明 $M$ 在 $K$ 内',r'\Needspace{13\baselineskip}证明 $M$ 在 $K$ 内')
    body = r'\widowpenalty=10000\clubpenalty=10000'+'\n'+body
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m:m[0]+r'\hypertarget{r382:four:'+(m[1] or m[2])+'}{}', body)
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\renewcommand{\newscope}{IV-4}
\setcounter{chapter}{4}
\setcounter{section}{4}
\setcounter{subsection}{7}
\markboth{第四卷第二分册}{代数预概形的基域变换}
\source{第四卷第二分册，文件第 77 至 81 页，原印第 80 至 84 页}
"""+body.replace(r'\hyperlink{new:IV-4:',r'\hyperlink{r382:four:')+'\n'
