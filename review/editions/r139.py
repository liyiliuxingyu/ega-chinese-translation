"""IV.1 Chapter 0 sections 14.2 and 14.3."""
import re
from delta import apply


def revise(book):
    return apply(book,'r139')


def reader(book):
    a=book.index(r'\subsection{闭子集的余维数}')
    b=book.index(r'\section{正则序列}',a)
    body=book[a:b].strip()
    assert body.count(r'\egap{')+body.count(r'\egas{')==12
    assert body.count(r'\tag{')==13 and body.count(r'\begin{tikzpicture}')==1
    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r139:0:'+(m[1] or m[2])+'}{}',body)
    return '\\raggedbottom\n'+r"""
\hypertarget{orig:IV.1:8}{}
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}
\setcounter{section}{14}
\setcounter{subsection}{1}
\markboth{第 0 章（续）　预备知识}{拓扑空间的组合维数}
\interfootnotelinepenalty=10000
"""+body.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r139:0:')+'\n'
