"""第五章预备笔记　孤立奇点与行列式"""
from collections import Counter
import re
from delta import apply


def revise(book):
    s=apply(book, 'r586')
    a=s.index('% begin r586')
    part=s[a:s.index('% end r586',a)]
    assert re.findall(r'\\hypertarget\{leaf:V[SQ]:([\w]+:\d+)\}', part)==['F:101', 'E:66', 'P:6', 'E:67', 'F:102', 'F:103', 'E:68']
    assert re.findall(r'\\ega[ps]\{([.\d]+)\}', part)==[]
    assert part.count(r'\begin{tikzcd}')==part.count(r'\end{tikzcd}')==2
    assert part.count(r'\arrow[')==17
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
    assert part.count(r'\cmt{') == 11
    return s


def reader(book):
    a=book.index('% begin r586')
    body=book[a:book.index('% end r586',a)].strip()
    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r586:row:'+(m[1] or m[2])+'}{}',body)
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\widowpenalty=10000\clubpenalty=10000
\setcounter{chapter}{5}
\renewcommand{\newscope}{V-S}
\markboth{第五章预备笔记　孤立奇点与行列式}{第五章预备笔记　孤立奇点与行列式}
\begingroup
\def\Sym{\operatorname{Sym}}
\def\gr{\operatorname{gr}}
\def\Oa{\OO}
\def\Pp{\mathscr P}
\def\Tt{\mathscr T}
"""+body.replace(r'\hyperlink{new:V-S:',r'\hyperlink{r586:row:')+r"""

"""
