"""IV.2, 4.6.1–4.6.13."""
import re
from delta import apply


def revise(book):
    s = apply(book, 'r366')
    a = s.index('% begin r366')
    part = s[a:s.index('% end r366', a)]
    assert re.findall(r'\\ega[ps]\{([.\d]+)\}', part) == ['4.6.1', '4.6.2', '4.6.3', '4.6.4', '4.6.5', '4.6.6', '4.6.7', '4.6.8', '4.6.9', '4.6.10', '4.6.11', '4.6.12', '4.6.13']
    assert part.count(r'\begin{tikzcd}') == part.count(r'\end{tikzcd}') == 0
    assert part.count(r'\arrow[') == 0
    assert re.findall(r'\\tag\{([.\d]+)\}', part) == []
    assert re.findall(r'\\hypertarget\{orig:IV\.2:(\d+)\}', part) == ['69', '70', '71']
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
    a = book.index('% begin r366')
    body = book[a:book.index('% end r366', a)].strip()
    body = body.replace(r'\egas{4.6.13}',r'\Needspace{12\baselineskip}\egas{4.6.13}')
    body = body.replace('再核对任意直积',r'\Needspace{7\baselineskip}再核对任意直积')
    body = body.replace(r'蕴含关系 d) $\Rightarrow$ a) $\Rightarrow$ b) $\Rightarrow$ c) 都是直接的。对最后一步，须用（4.6.10）',r'蕴含关系 $\,\mathrm{d)}\Rightarrow\mathrm{a)}\Rightarrow\mathrm{b)}\Rightarrow\mathrm{c)}$ 都是直接的。对最后一步，须用（4.6.10）')
    body = r'\widowpenalty=10000\clubpenalty=10000'+'\n'+body
    body = re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                  lambda m:m[0]+r'\hypertarget{r366:four:'+(m[1] or m[2])+'}{}', body)
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\renewcommand{\newscope}{IV-4}
\setcounter{chapter}{4}
\setcounter{section}{4}
\setcounter{subsection}{5}
\markboth{第四卷第二分册}{代数预概形的基域变换}
\source{第四卷第二分册，文件第 65 至 68 页，原印第 68 至 71 页}
"""+body.replace(r'\hyperlink{new:IV-4:',r'\hyperlink{r366:four:')+'\n'
