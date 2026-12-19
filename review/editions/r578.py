"""第五章预备笔记　奇异零点与主部"""
from collections import Counter
import re
from delta import apply


def revise(book):
    s=apply(book, 'r578')
    a=s.index('% begin r578')
    part=s[a:s.index('% end r578',a)]
    assert re.findall(r'\\hypertarget\{leaf:V[SQ]:([\w]+:\d+)\}', part)==['P:1', 'E:62', 'F:95', 'P:2', 'F:96', 'P:3', 'E:63', 'F:97', 'F:98']
    assert re.findall(r'\\ega[ps]\{([.\d]+)\}', part)==['1', '2', '3', '4', '5']
    assert part.count(r'\begin{tikzcd}')==part.count(r'\end{tikzcd}')==0
    assert part.count(r'\arrow[')==0
    ht=Counter(re.findall(r'\\hypertarget\{([^{}]+)\}',s))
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
    assert part.count(r'\cmt{') == 14
    assert part.count(r'\ednote{') == 1
    assert part.count(r'\label{ega:V-short}') == 1
    return s


def reader(book):
    a=book.index('% begin r578')
    body=book[a:book.index('% end r578',a)].strip()
    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r578:row:'+(m[1] or m[2])+'}{}',body)
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\widowpenalty=10000\clubpenalty=10000
\setcounter{chapter}{5}
\renewcommand{\newscope}{V-S}
\markboth{第五章预备笔记　奇异零点与主部}{第五章预备笔记　奇异零点与主部}
\setcounter{secnumdepth}{-2}
\part{预备笔记：已译部分}
\setcounter{secnumdepth}{2}
"""+body.replace(r'\hyperlink{new:V-S:',r'\hyperlink{r578:row:')+r"""
\endgroup
"""
