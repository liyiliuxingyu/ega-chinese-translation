"""第五章预备笔记　射影丛上的有效相对除子"""
from collections import Counter
import re
from delta import apply


def revise(book):
    s=apply(book, 'r642')
    a=s.index('% begin r642')
    part=s[a:s.index('% end r642',a)]
    assert re.findall(r'\\hypertarget\{leaf:V[SQL]:([\w]+:\d+)\}', part)==['F:120', 'E:93', 'P:8', 'F:121', 'E:94']
    assert re.findall(r'\\ega[ps]\{([.\d]+)\}', part)==['2.1', '2.2', '2.3', '2.4']
    assert part.count(r'\begin{tikzcd}')==part.count(r'\end{tikzcd}')==0
    assert part.count(r'\arrow[')==0
    ht=Counter(re.findall(r'\\hypertarget\{([^{}]+)\}',s))
    if r'\hyperlink{para:1:' in part:
        j=s.index('% BEGIN text/ch1.tex')
        for n in re.findall(r'\\ega(?:par|statement)\{([\d.]+)\}',s[j:s.index('% END text/ch1.tex',j)]):
            ht['para:1:'+n]+=1
    if r'\hyperlink{para:2:' in part:
        j=s.index('% BEGIN text/ch2.tex')
        for n in re.findall(r'\\ega(?:par|statement)\{([\d.]+)\}',s[j:s.index('% END text/ch2.tex',j)]):
            ht['para:2:'+n]+=1
    if r'\hyperlink{para:3:' in part:
        j=s.index('% BEGIN text/ch3_01_05.tex')
        for n in re.findall(r'\\ega(?:par|statement)\{([\d.]+)\}',s[j:s.index('% END text/ch3_01_05.tex',j)]):
            ht['para:3:'+n]+=1
    scopes=re.split(r'(?:\\renewcommand\{\\newscope\}|\\def\\newscope)\{([^}]+)\}',s)
    for scope, group in zip(scopes[1::2],scopes[2::2]):
        for n in re.findall(r'\\ega[ps]\{([\d.]+)\}',group):
            ht['new:'+scope+':'+n]+=1
    for k in re.findall(r'\\hyper(?:link|target)\{([^{}]+)\}',part):
        assert ht[k]==1, (k,ht[k])
    for k in re.findall(r'\\hyperref\[([^\]]+)\]',part):
        assert s.count(r'\label{'+k+'}')==1,k
    for k in re.findall(r'\\cmt\{([^{}]+)\}',part):
        assert s.count(r'\cmt{'+k+'}')==1,k
    assert part.count(r'\cmt{')==8
    assert part.count(r'\ednote{')==0
    return s


def reader(book):
    a=book.index('% begin r642')
    body=book[a:book.index('% end r642',a)].strip()
    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r642:row:'+(m[1] or m[2])+'}{}',body)
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\widowpenalty=10000\clubpenalty=10000
\setcounter{chapter}{5}
\renewcommand{\newscope}{V-L}
\markboth{第五章预备笔记　射影丛上的有效相对除子}{第五章预备笔记　射影丛上的有效相对除子}
\begingroup
\def\newscope{V-L}
\def\MM{\mathscr M}
\def\EE{\mathscr E}
\def\Pic{\operatorname{Pic}}
\def\Sym{\operatorname{Sym}}
\def\Proj{\operatorname{Proj}}
\def\Spec{\operatorname{Spec}}
\def\Hom{\operatorname{Hom}}
\def\Aut{\operatorname{Aut}}
\def\End{\operatorname{End}}
\def\Div{\operatorname{Div}}
"""+body.replace(r'\hyperlink{new:V-L:',r'\hyperlink{r642:row:')+r"""

"""
