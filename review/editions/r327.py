"""IV.1 Chapter 0, 20.4.1–7."""
import re
from delta import apply


def revise(book):
    return apply(book,'r327')


def reader(book):
    a=book.index(r'\subsection{主部与微分}')
    b=book.index(r'\egas{20.4.8}{定理}',a)

    body=book[a:b].strip()
    assert body.count(r'\egap{')+body.count(r'\egas{')==7
    assert body.count(r'\tag{')==7
    assert body.count(r'\begin{tikzcd}')==0

    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r327:0:'+(m[1] or m[2])+'}{}',body)
    return '\\raggedbottom\n'+r"""
\hypertarget{orig:IV.1:123}{}
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}
\setcounter{section}{20}
\setcounter{subsection}{3}
\markboth{第 0 章（续）　预备知识}{导子与微分}
\interfootnotelinepenalty=10000
"""+body.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r327:0:')+'\n'
