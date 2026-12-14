"""IV.1 Chapter 0 section 16.1."""
import re
from delta import apply


def revise(book):
    return apply(book,'r155')


def reader(book):
    a=book.index(r'\section{诺特局部环中的维数与深度}')
    b=book.index(r'\subsection{诺特半局部环的维数}',a)
    body=book[a:b].strip()
    assert body.count(r'\egap{')+body.count(r'\egas{')==10
    assert body.count(r'\tag{')==17
    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r155:0:'+(m[1] or m[2])+'}{}',body)
    return '\\raggedbottom\n'+r"""
\hypertarget{orig:IV.1:22}{}
\setcounter{chapter}{0}
\setcounter{section}{15}
\markboth{第 0 章（续）　预备知识}{诺特局部环中的维数与深度}
\interfootnotelinepenalty=10000
"""+body.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r155:0:')+'\n'
