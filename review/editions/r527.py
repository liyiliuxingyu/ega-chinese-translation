"""IV.1 Chapter 0, 23.2.1–23.2.6."""
import re
from delta import apply


def revise(book):
    return apply(book,'r527')


def reader(book):
    a=book.index(r'\subsection{诺特局部整环的整闭包}')
    b=book.index(r'\egas{23.2.7}{命题（Y. Mori）}',a)

    body=book[a:b].strip()
    assert body.count(r'\egap{')+body.count(r'\egas{')==6
    assert body.count(r'\tag{')==2
    assert body.count(r'\begin{tikzcd}')==0

    body=body.replace(r'\egas{23.2.6}',r'\newpage\egas{23.2.6}')
    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r527:0:'+(m[1] or m[2])+'}{}',body)
    return '\\raggedbottom\n'+r"""
\hypertarget{orig:IV.1:217}{}
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}
\setcounter{section}{23}
\setcounter{subsection}{1}
\markboth{第 0 章（续）　预备知识}{日本环}
\interfootnotelinepenalty=10000
"""+body.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r527:0:')+'\n'
