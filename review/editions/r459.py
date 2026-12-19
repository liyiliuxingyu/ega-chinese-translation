"""IV.1 Chapter 0, 22.3.1 to 22.3.4."""
import re
from delta import apply


def revise(book):
    return apply(book,'r459')


def reader(book):
    a=book.index(r'\subsection{应用于某些局部环与其完备化之间的关系}')
    b=book.index(r'% END continuations/iv0_22_3.tex',a)

    body=book[a:b].strip()
    assert body.count(r'\egap{')+body.count(r'\egas{')==4
    assert body.count(r'\tag{')==0
    assert body.count(r'\begin{tikzcd}')==1

    body=body.replace(r'\egas{22.3.3}',r'\newpage\egas{22.3.3}')
    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r459:0:'+(m[1] or m[2])+'}{}',body)
    return '\\raggedbottom\n'+r"""

\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}
\setcounter{section}{22}
\setcounter{subsection}{2}
\markboth{第 0 章（续）　预备知识}{形式光滑性与正则性的微分判据}
\interfootnotelinepenalty=10000
"""+body.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r459:0:')+'\n'
