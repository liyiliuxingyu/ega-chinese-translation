"""IV.1 Chapter 0 sections 15.1.13 to 15.1.21."""
import re
from delta import apply


def revise(book):
    return apply(book,'r147')


def reader(book):
    a=book.index(r'\src{\hyperlink{orig:IV.1:17}')
    b=book.index(r'\subsection{\texorpdfstring{$\F$}{F}-正则序列}',a)
    body=book[a:b].strip()
    assert body.count(r'\egap{')+body.count(r'\egas{')==9
    assert body.count(r'\tag{')==0
    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r147:0:'+(m[1] or m[2])+'}{}',body)
    return '\\raggedbottom\n'+r"""
\hypertarget{orig:IV.1:17}{}
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}
\setcounter{section}{15}
\setcounter{subsection}{1}
\noindent\textbf{\S\,15.1\quad $M$-正则序列与 $M$-拟正则序列（续）}\par
\markboth{第 0 章（续）　预备知识}{正则序列与拟正则序列}
\interfootnotelinepenalty=10000
"""+body.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r147:0:')+'\n'
