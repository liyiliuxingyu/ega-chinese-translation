"""IV.1 Chapter 0, 20.6.14–19."""
import re
from delta import apply


def revise(book):
    return apply(book,'r359')


def reader(book):
    a=book.index(r'\egap{20.6.14}')
    b=book.index(r'\egas{20.6.20}{推论}',a)
    a=book.rindex(r'\src{',0,a)
    body=book[a:b].strip()
    assert body.count(r'\egap{')+body.count(r'\egas{')==6
    assert body.count(r'\tag{')==16
    assert body.count(r'\begin{tikzcd}')==5

    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r359:0:'+(m[1] or m[2])+'}{}',body)
    return '\\raggedbottom\n'+r"""
\hypertarget{orig:IV.1:140}{}
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}
\setcounter{section}{20}
\setcounter{subsection}{6}
\markboth{第 0 章（续）　预备知识}{导子与微分}
\interfootnotelinepenalty=10000
"""+body.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r359:0:')+'\n'
