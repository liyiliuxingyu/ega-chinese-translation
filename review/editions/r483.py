"""IV.1 Chapter 0, 22.5.5 to 22.5.7."""
import re
from delta import apply


def revise(book):
    return apply(book,'r483')


def reader(book):
    a=book.index(r'\egap{22.5.5}')
    b=book.index(r'\egas{22.5.8}{定理}',a)
    b=min([b]+[book.index(mark,a,b) for mark in ('现在可以证明',r'\src{') if mark in book[a:b]])
    a=book.rindex(r'\src{',0,a)
    body=book[a:b].strip()
    assert body.count(r'\egap{')+body.count(r'\egas{')==3
    assert body.count(r'\tag{')==2
    body=body.replace(r'\egas{22.5.6}',r'\newpage\egas{22.5.6}')
    assert body.count(r'\begin{tikzcd}')==0

    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r483:0:'+(m[1] or m[2])+'}{}',body)
    return '\\raggedbottom\n'+r"""

\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}
\setcounter{section}{22}
\setcounter{subsection}{5}
\markboth{第 0 章（续）　预备知识}{形式光滑性与正则性的微分判据}
\interfootnotelinepenalty=10000
"""+body.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r483:0:')+'\n'
