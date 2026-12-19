"""IV.2, 5.6.1–5.6.7."""
import re
from delta import apply


def revise(book):
    s = apply(book, 'r402')
    a = s.index('% begin r402')
    part = s[a:s.index('% end r402', a)]
    assert re.findall(r'\\ega[ps]\{([.\d]+)\}', part) == ['5.6.1', '5.6.2', '5.6.3', '5.6.4', '5.6.5', '5.6.6', '5.6.7']
    assert part.count(r'\begin{tikzcd}') == part.count(r'\end{tikzcd}') == 0
    assert part.count(r'\arrow[') == 0
    assert re.findall(r'\\tag\{([.\d]+)\}', part) == ['5.6.1.1', '5.6.1.2', '5.6.1.3', '5.6.1.4', '5.6.1.5', '5.6.5.1', '5.6.5.2', '5.6.5.3', '5.6.6.1', '5.6.6.2', '5.6.7.1']
    assert re.findall(r'\\hypertarget\{orig:IV\.2:(\d+)\}', part) == ['98', '99', '100', '101']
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
    assert part.count(r'\footnote{') == 2
    assert part.count(r'\hyperlink{err3a:iv2:5.6.1}') == 1
    assert part.count(r'\hyperlink{err3a:iv2:5.6.5}') == 1
    return s


def reader(book):
    a = book.index('% begin r402')
    body = book[a:book.index('% end r402', a)].strip()
    body = r'\widowpenalty=10000\clubpenalty=10000'+'\n'+body
    body = body.replace(r'\noindent\textbf{译者补证（可构造性',r'\Needspace{10\baselineskip}\noindent\textbf{译者补证（可构造性')
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m:m[0]+r'\hypertarget{r402:four:'+(m[1] or m[2])+'}{}', body)
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\renewcommand{\newscope}{IV-5}
\setcounter{chapter}{4}
\setcounter{section}{5}
\setcounter{subsection}{5}
\markboth{第四卷第二分册}{局部诺特预概形的维数、深度与正则性}
\source{第四卷第二分册，文件第 94 至 98 页，原印第 97 至 101 页}
"""+body.replace(r'\hyperlink{new:IV-5:',r'\hyperlink{r402:four:')+'\n'
