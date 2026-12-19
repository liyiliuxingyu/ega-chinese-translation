"""IV.2, 5.10.1–5.10.9."""
import re
from delta import apply


def revise(book):
    s = apply(book, 'r422')
    a = s.index('% begin r422')
    part = s[a:s.index('% end r422', a)]
    assert re.findall(r'\\ega[ps]\{([.\d]+)\}', part) == ['5.10.1', '5.10.2', '5.10.3', '5.10.4', '5.10.5', '5.10.6', '5.10.7', '5.10.8', '5.10.8.1', '5.10.9']
    assert part.count(r'\begin{tikzcd}') == part.count(r'\end{tikzcd}') == 1
    assert part.count(r'\arrow[') == 10
    assert re.findall(r'\\tag\{([.\d]+)\}', part) == ['5.10.1.1']
    assert re.findall(r'\\hypertarget\{orig:IV\.2:(\d+)\}', part) == ['115', '116', '117']
    for n in re.findall(r'\\hyperref\[([^\]]+)\]', part):
        assert s.count(r'\label{'+n+'}') == 1, n
    scopes = {
        '0': ('% BEGIN text/introduction.tex', '% BEGIN text/ch0_08_13.tex'),
        '1': ('% BEGIN text/ch1.tex', '% END text/ch1.tex'),
        '2': ('% BEGIN text/ch2.tex', '% END text/ch2.tex'),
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
    assert part.count(r'\arrow[d]') == 3
    assert part.count(r'\hyperlink{cov:3:7.8.6.1}') == 1
    return s


def reader(book):
    a = book.index('% begin r422')
    body = book[a:book.index('% end r422', a)].strip()
    body = r'\widowpenalty=10000\clubpenalty=10000'+'\n'+body
    body=body.replace(r'\noindent\textbf{译者补证（交集',r'\Needspace{10\baselineskip}\noindent\textbf{译者补证（交集')
    body=body.replace('其中两行均正合',r'\Needspace{6\baselineskip}其中两行均正合')
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m:m[0]+r'\hypertarget{r422:four:'+(m[1] or m[2])+'}{}', body)
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\renewcommand{\newscope}{IV-5}
\setcounter{chapter}{4}
\setcounter{section}{5}
\setcounter{subsection}{9}
\markboth{第四卷第二分册}{局部诺特预概形的维数、深度与正则性}
\source{第四卷第二分册，文件第 111 至 114 页，原印第 114 至 117 页}
"""+body.replace(r'\hyperlink{new:IV-5:',r'\hyperlink{r422:four:')+'\n'
