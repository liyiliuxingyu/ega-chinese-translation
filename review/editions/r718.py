"""IV.3, 15.7.9–15.7.10."""
import re
from delta import apply


def revise(book):
    s = apply(book, 'r718')
    a = s.index('% begin r718')
    part = s[a:s.index('% end r718', a)]
    assert re.findall(r'\\ega[ps]\{([.\d]+)\}', part) == ['15.7.9', '15.7.10']
    assert part.count(r'\begin{tikzcd}') == part.count(r'\end{tikzcd}') == 0
    assert part.count(r'\arrow[') == 0
    assert re.findall(r'\\tag\{([.\d]+)\}', part) == []
    assert re.findall(r'\\hypertarget\{orig:IV\.3:(\d+)\}', part) == ['246', '247']
    for n in re.findall(r'\\hyperref\[([^\]]+)\]', part):
        assert s.count(r'\label{'+n+'}') == 1, n
    scopes = {
        '0': ('% BEGIN text/introduction.tex', '% BEGIN text/ch0_08_13.tex'),
        '1': ('% BEGIN text/ch1.tex', '% END text/ch1.tex'),
        '2': ('% BEGIN text/ch2.tex', '% END text/ch2.tex'),
        '3': ('% BEGIN text/ch3_01_05.tex', '% END text/ch3_01_05.tex'),
    }
    section = s[s.index(r'\renewcommand{\newscope}{IV-13-15}'):s.index(r'\renewcommand{\newscope}{IV-16}')]
    for key in re.findall(r'\\hyperlink\{([^}]+)\}', part):
        if key.startswith('para:'):
            _, chapter, n = key.split(':')
            x, y = scopes[chapter]
            assert re.search(r'\\ega(?:par|statement)\{'+re.escape(n)+r'\}', s[s.index(x):s.index(y)]), key
        elif key.startswith('new:0-IV:'):
            i = s.index(r'\renewcommand{\newscope}{0-IV}')
            j = s.index(r'\renewcommand{\newscope}{IV-1}', i)
            assert re.search(r'\\ega[ps]\{'+re.escape(key.split(':')[-1])+r'\}', s[i:j]), key
        elif key.startswith('new:IV-13-15:'):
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
    a = book.index('% begin r718')
    body = book[a:book.index('% end r718', a)].strip()
    k = r'\par\medskip\noindent\textbf{译者补证'
    body = body.replace(k, r'\clearpage ' + k)
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m:m[0]+r'\hypertarget{r718:four:'+(m[1] or m[2])+'}{}', body)
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\renewcommand{\newscope}{IV-13-15}
\setcounter{chapter}{4}
\setcounter{section}{15}
\setcounter{subsection}{7}
\markboth{第四卷第三分册}{普遍开态射的纤维研究}
\source{第四卷第三分册，文件第 244 至 246 页，原印第 245 至 247 页}
\hypertarget{orig:IV.3:245}{}
"""+body.replace(r'\hyperlink{new:IV-13-15:',r'\hyperlink{r718:four:')+'\n'
