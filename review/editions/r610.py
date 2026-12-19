"""第五章预备笔记　光滑二次型与修正判别式"""
from collections import Counter
import re
from delta import apply


def revise(book):
    s=apply(book, 'r610')
    a=s.index('% begin r610')
    part=s[a:s.index('% end r610',a)]
    assert re.findall(r'\\hypertarget\{leaf:V[SQ]:([\w]+:\d+)\}', part)==['F:161', 'E:78', 'F:162', 'E:79', 'F:163', 'E:80', 'F:164']
    assert re.findall(r'\\ega[ps]\{([.\d]+)\}', part)==['16.1', '16.2', '16.3', '16.4', '16.5', '16.6', '16.7', '16.8']
    assert part.count(r'\begin{tikzcd}')==part.count(r'\end{tikzcd}')==0
    assert part.count(r'\arrow[')==0
    ht=Counter(re.findall(r'\\hypertarget\{([^{}]+)\}',s))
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
    assert part.count(r'\cmt{')==15
    assert part.count(r'\ednote{')==2
    return s


def reader(book):
    a=book.index('% begin r610')
    body=book[a:book.index('% end r610',a)].strip()
    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r610:row:'+(m[1] or m[2])+'}{}',body)
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\widowpenalty=10000\clubpenalty=10000
\setcounter{chapter}{5}
\renewcommand{\newscope}{V-Q}
\markboth{第五章预备笔记　光滑二次型与修正判别式}{第五章预备笔记　光滑二次型与修正判别式}
"""+body.replace(r'\hyperlink{new:V-Q:',r'\hyperlink{r610:row:')+r"""

"""
