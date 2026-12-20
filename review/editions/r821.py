"""EGA IV.1, Chapter 0. On the existence question in 19.7.3 (i)."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r821')


def reader(book):
    a=book.index(r'\egas{19.7.2}{定理}')
    b=book.index('% END continuations/iv0_19_7.tex',a)
    body=book[a:b].strip()
    assert body.count(r'\egas{')==2 and body.count(r'\begin{tikzcd}')==1
    body=re.sub(r'\\egas\{([\d.]+)\}\{[^{}]+\}',lambda m:m[0]+r'\hypertarget{r821:0:'+m[1]+'}{}',body)
    return r"""
\raggedbottom\setcounter{chapter}{0}
\renewcommand{\newscope}{0-IV}
\setcounter{section}{19}\setcounter{subsection}{7}
\interfootnotelinepenalty=10000
\markboth{第 0 章（续）　预备知识}{形式光滑代数的提升}
\hypertarget{orig:IV.1:108}{}
""" + body.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r821:0:')+'\n'
