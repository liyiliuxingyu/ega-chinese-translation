"""IV.2, 4.5.15–4.5.21."""
import re
from delta import apply


def revise(book):
    s = apply(book, 'r362')
    a = s.index('% begin r362')
    part = s[a:s.index('% end r362', a)]
    assert re.findall(r'\\ega[ps]\{([.\d]+)\}', part) == ['4.5.15', '4.5.16', '4.5.17', '4.5.18', '4.5.19', '4.5.19.1', '4.5.19.3', '4.5.20', '4.5.21']
    assert part.count(r'\begin{tikzcd}') == part.count(r'\end{tikzcd}') == 3
    assert part.count(r'\arrow[') == 20
    assert re.findall(r'\\tag\{([.\d]+)\}', part) == ['4.5.19.2']
    assert re.findall(r'\\hypertarget\{orig:IV\.2:(\d+)\}', part) == ['66', '67', '68']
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
    assert part.count(r'\origfootnote{') == 1
    return s


def reader(book):
    a = book.index('% begin r362')
    body = book[a:book.index('% end r362', a)].strip()
    body = body.replace(r'\egas{4.5.20}',r'\Needspace{8\baselineskip}\egas{4.5.20}')
    body = r'\widowpenalty=10000\clubpenalty=10000'+'\n'+body
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m:m[0]+r'\hypertarget{r362:four:'+(m[1] or m[2])+'}{}', body)
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\renewcommand{\newscope}{IV-4}
\setcounter{chapter}{4}
\setcounter{section}{4}
\setcounter{subsection}{5}
\markboth{第四卷第二分册}{代数预概形的基域变换}
\source{第四卷第二分册，文件第 62 至 65 页，原印第 65 至 68 页}
"""+body.replace(r'\hyperlink{new:IV-4:',r'\hyperlink{r362:four:')+'\n'
