"""IV.2, 2.7.2–2.7.3."""
import re
from delta import apply


def revise(book):
    s = apply(book, 'r314')
    a = s.index('% begin r314')
    part = s[a:s.index('% end r314', a)]
    assert re.findall(r'\\ega[ps]\{([.\d]+)\}', part) == ['2.7.2', '2.7.3']
    assert part.count(r'\begin{tikzcd}') == part.count(r'\end{tikzcd}') == 0
    assert part.count(r'\arrow[') == 0
    assert re.findall(r'\\tag\{([.\d]+)\}', part) == []
    assert re.findall(r'\\hypertarget\{orig:IV\.2:(\d+)\}', part) == ['33']
    for n in re.findall(r'\\hyperref\[([^\]]+)\]', part):
        assert s.count(r'\label{'+n+'}') == 1, n
    scopes = {
        '0': ('% BEGIN text/introduction.tex', '% BEGIN text/ch0_08_13.tex'),
        '1': ('% BEGIN text/ch1.tex', '% END text/ch1.tex'),
        '2': ('% BEGIN text/ch2.tex', '% END text/ch2.tex'),
    }
    section = s[s.index(r'\renewcommand{\newscope}{IV-2}'):s.index(r'\renewcommand{\newscope}{IV-3}')]
    for key in re.findall(r'\\hyperlink\{([^}]+)\}', part):
        if key.startswith('para:'):
            _, chapter, n = key.split(':')
            x, y = scopes[chapter]
            assert re.search(r'\\ega(?:par|statement)\{'+re.escape(n)+r'\}', s[s.index(x):s.index(y)]), key
        elif key.startswith('new:IV-2:'):
            assert re.search(r'\\ega[ps]\{'+re.escape(key.split(':')[-1])+r'\}', section), key
        elif key.startswith('new:IV-'):
            _, group, n = key.split(':')
            start = s.index(r'\renewcommand{\newscope}{'+group+'}')
            end = s.index(r'\renewcommand{\newscope}', start+1)
            assert re.search(r'\\ega[ps]\{'+re.escape(n)+r'\}', s[start:end]), key
        elif key.startswith('errIII:'):
            assert s.count(r'\errIII{'+key.split(':')[-1]+'}') == 1, key
        else:
            assert s.count(r'\hypertarget{'+key+'}{}') == 1, key
    return s


def reader(book):
    a = book.index('% begin r314')
    body = book[a:book.index('% end r314', a)].strip()
    body = body.replace('为典范同态。像前面一样，',r'为典范同态。\par\newpage 像前面一样，')
    body = body.replace(r'（ii）沿用', r'\newpage（ii）沿用')
    body = body.replace(r'\noindent\textbf{译者补例',r'\newpage\noindent\textbf{译者补例')
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m:m[0]+r'\hypertarget{r314:four:'+(m[1] or m[2])+'}{}', body)
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\renewcommand{\newscope}{IV-2}
\setcounter{chapter}{4}
\setcounter{section}{2}
\setcounter{subsection}{7}
\markboth{第四卷第二分册}{基变换与平坦性}
\source{第四卷第二分册，文件第 29 至 30 页，原印第 32 至 33 页}
"""+body.replace(r'\hyperlink{new:IV-2:',r'\hyperlink{r314:four:')+'\n'
