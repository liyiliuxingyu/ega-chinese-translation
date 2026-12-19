"""第五章预备笔记　光滑二次型的同构函子"""
from collections import Counter
import re
from delta import apply


def revise(book):
    s=apply(book, 'r614')
    a=s.index('% begin r614')
    part=s[a:s.index('% end r614',a)]
    assert re.findall(r'\\hypertarget\{leaf:V[SQ]:([\w]+:\d+)\}', part)==['E:81', 'F:165', 'F:166', 'E:82', 'F:167']
    assert re.findall(r'\\ega[ps]\{([.\d]+)\}', part)==['16.9', '16.10', '16.11']
    assert part.count(r'\begin{tikzcd}')==part.count(r'\end{tikzcd}')==1
    assert part.count(r'\arrow[')==4
    ht=Counter(re.findall(r'\\hypertarget\{([^{}]+)\}',s))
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
    a=book.index('% begin r614')
    body=book[a:book.index('% end r614',a)].strip()
    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r614:row:'+(m[1] or m[2])+'}{}',body)
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\widowpenalty=10000\clubpenalty=10000
\setcounter{chapter}{5}
\renewcommand{\newscope}{V-Q}
\markboth{第五章预备笔记　光滑二次型的同构函子}{第五章预备笔记　光滑二次型的同构函子}
"""+body.replace(r'\hyperlink{new:V-Q:',r'\hyperlink{r614:row:')+r"""
\endgroup
"""
