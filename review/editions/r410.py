"""IV.2, 5.7.1–5.7.8."""
import re
from delta import apply


def revise(book):
    s = apply(book, 'r410')
    a = s.index('% begin r410')
    part = s[a:s.index('% end r410', a)]
    assert re.findall(r'\\ega[ps]\{([.\d]+)\}', part) == ['5.7.1', '5.7.2', '5.7.3', '5.7.4', '5.7.5', '5.7.6', '5.7.7', '5.7.8']
    assert part.count(r'\begin{tikzcd}') == part.count(r'\end{tikzcd}') == 0
    assert part.count(r'\arrow[') == 0
    assert re.findall(r'\\tag\{([.\d]+)\}', part) == ['5.7.1.1', '5.7.2.1', '5.7.2.2', '5.7.4.1', '5.7.4.2']
    assert re.findall(r'\\hypertarget\{orig:IV\.2:(\d+)\}', part) == ['104', '105', '106']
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
    assert part.count(r'\mbox{7.5.1.1}') == 1
    assert part.count(r'\hyperref[eq:0-IV:16.4.6.1]') == 1
    return s


def reader(book):
    a = book.index('% begin r410')
    body = book[a:book.index('% end r410', a)].strip()
    body = r'\widowpenalty=10000\clubpenalty=10000'+'\n'+body
    body=body.replace(r'\egas{5.7.6}',r'\Needspace{13\baselineskip}\egas{5.7.6}')
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m:m[0]+r'\hypertarget{r410:four:'+(m[1] or m[2])+'}{}', body)
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\renewcommand{\newscope}{IV-5}
\setcounter{chapter}{4}
\setcounter{section}{5}
\setcounter{subsection}{6}
\markboth{第四卷第二分册}{局部诺特预概形的维数、深度与正则性}
\source{第四卷第二分册，文件第 100 至 103 页，原印第 103 至 106 页}
"""+body.replace(r'\hyperlink{new:IV-5:',r'\hyperlink{r410:four:')+'\n'
