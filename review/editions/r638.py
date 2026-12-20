"""第五章预备笔记　射影丛的态射、同构与射影群"""
from collections import Counter
import re
from delta import apply


def revise(book):
    s=apply(book, 'r638')
    a=s.index('% begin r638')
    part=s[a:s.index('% end r638',a)]
    assert re.findall(r'\\hypertarget\{leaf:V[SQL]:([\w]+:\d+)\}', part)==['F:117', 'P:6', 'F:118', 'E:91', 'F:119', 'E:92', 'P:7']
    assert re.findall(r'\\ega[ps]\{([.\d]+)\}', part)==['1.6', '1.7', '1.8', '1.9']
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
    assert part.count(r'\cmt{')==13
    assert part.count(r'\ednote{')==0
    return s


def reader(book):
    a=book.index('% begin r638')
    body=book[a:book.index('% end r638',a)].strip()
    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r638:row:'+(m[1] or m[2])+'}{}',body)
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\widowpenalty=10000\clubpenalty=10000
\setcounter{chapter}{5}
\renewcommand{\newscope}{V-L}
\markboth{第五章预备笔记　射影丛的态射、同构与射影群}{第五章预备笔记　射影丛的态射、同构与射影群}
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
"""+body.replace(r'\hyperlink{new:V-L:',r'\hyperlink{r638:row:')+r"""
\endgroup
"""
