"""IV.2, 5.12.1–5.12.10."""
import re
from delta import apply


def revise(book):
    s = apply(book, 'r434')
    a = s.index('% begin r434')
    part = s[a:s.index('% end r434', a)]
    assert re.findall(r'\\ega[ps]\{([.\d]+)\}', part) == ['5.12.1', '5.12.2', '5.12.3', '5.12.4', '5.12.5', '5.12.6', '5.12.7', '5.12.8', '5.12.9', '5.12.10']
    assert part.count(r'\begin{tikzcd}') == part.count(r'\end{tikzcd}') == 0
    assert part.count(r'\arrow[') == 0
    assert re.findall(r'\\tag\{([.\d]+)\}', part) == ['5.12.1.1']
    assert re.findall(r'\\hypertarget\{orig:IV\.2:(\d+)\}', part) == ['127', '128', '129', '130', '131']
    for n in re.findall(r'\\hyperref\[([^\]]+)\]', part):
        assert s.count(r'\label{'+n+'}') == 1, n
    scopes = {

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
    assert part.count(r'\origfootnote{') == 1
    assert part.count('译者补证') == 3
    assert part.count(r'\hyperlink{errIII:30}') == 1
    return s


def reader(book):
    a = book.index('% begin r434')
    body = book[a:book.index('% end r434', a)].strip()
    body = r'\widowpenalty=10000\clubpenalty=10000'+'\n'+body
    body=body.replace(r'\noindent\textbf{译者补证（局部化',r'\Needspace{11\baselineskip}\noindent\textbf{译者补证（局部化')
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m:m[0]+r'\hypertarget{r434:four:'+(m[1] or m[2])+'}{}', body)
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\renewcommand{\newscope}{IV-5}
\setcounter{chapter}{4}
\setcounter{section}{5}
\setcounter{subsection}{11}
\markboth{第四卷第二分册}{局部诺特预概形的维数、深度与正则性}
\source{第四卷第二分册，文件第 123 至 128 页，原印第 126 至 131 页}
"""+body.replace(r'\hyperlink{new:IV-5:',r'\hyperlink{r434:four:')+'\n'
