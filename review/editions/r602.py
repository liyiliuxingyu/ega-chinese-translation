"""第五章预备笔记　初等增广与奇点"""
from collections import Counter
import re
from delta import apply


def revise(book):
    s=apply(book, 'r602')
    a=s.index('% begin r602')
    part=s[a:s.index('% end r602',a)]
    assert re.findall(r'\\hypertarget\{leaf:V[SQ]:([\w]+:\d+)\}', part)==['E:76', 'F:160', 'F:159', 'E:77']
    assert re.findall(r'\\ega[ps]\{([.\d]+)\}', part)==['15.2', '15.3', '15.4', '15.5', '15.6']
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
    assert part.count(r'\cmt{')==10
    assert part.count(r'\ednote{')==0
    return s


def reader(book):
    a=book.index('% begin r602')
    body=book[a:book.index('% end r602',a)].strip()
    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r602:row:'+(m[1] or m[2])+'}{}',body)
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\widowpenalty=10000\clubpenalty=10000
\setcounter{chapter}{5}
\renewcommand{\newscope}{V-S}
\markboth{第五章预备笔记　初等增广与奇点}{第五章预备笔记　初等增广与奇点}
"""+body.replace(r'\hyperlink{new:V-S:',r'\hyperlink{r602:row:')+r"""

"""
