"""IV.1 Chapter 0, 23.1.1–23.1.3."""
import re
from delta import apply


def revise(book):
    return apply(book,'r519')


def reader(book):
    a=book.index(r'\section{日本环}\hypertarget{heading:0:23}')
    b=book.index(r'\egas{23.1.4}{推论}',a)

    body=book[a:b].strip()
    assert body.count(r'\egap{')+body.count(r'\egas{')==4
    assert body.count(r'\tag{')==1
    assert body.count(r'\begin{tikzcd}')==0

    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r519:0:'+(m[1] or m[2])+'}{}',body)
    return '\\raggedbottom\n'+r"""
\hypertarget{orig:IV.1:213}{}
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}
\setcounter{section}{22}
\setcounter{subsection}{7}
\markboth{第 0 章（续）　预备知识}{日本环}
\interfootnotelinepenalty=10000
"""+body.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r519:0:')+'\n'
