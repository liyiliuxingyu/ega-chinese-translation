"""IV.1 Chapter 0 section 17.2."""
import re
from delta import apply


def revise(book):
    return apply(book,'r179')


def reader(book):
    a=book.index(r'\subsection{模的射影维数与内射维数回顾}')
    b=book.index(r'% END continuations/iv0_17_2.tex',a)
    body=book[a:b].strip()
    assert body.count(r'\egap{')+body.count(r'\egas{')==15
    assert body.count(r'\tag{')==6
    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r179:0:'+(m[1] or m[2])+'}{}',body)
    return '\\raggedbottom\n'+r"""
\hypertarget{orig:IV.1:42}{}
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}
\setcounter{section}{17}
\setcounter{subsection}{1}
\markboth{第 0 章（续）　预备知识}{正则环}
\interfootnotelinepenalty=10000
"""+body.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r179:0:')+'\n'
