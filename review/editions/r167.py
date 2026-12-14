"""IV.1 Chapter 0 section 16.4."""
import re
from delta import apply


def revise(book):
    return apply(book,'r167')


def reader(book):
    a=book.index(r'\subsection[深度与余深度]')
    b=book.index(r'\subsection{Cohen--Macaulay模}',a)
    body=book[a:b].strip()
    assert body.count(r'\egap{')+body.count(r'\egas{')==13
    assert body.count(r'\tag{')==6
    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r167:0:'+(m[1] or m[2])+'}{}',body)
    return '\\raggedbottom\n'+r"""
\hypertarget{orig:IV.1:32}{}
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}
\setcounter{section}{16}
\setcounter{subsection}{3}
\markboth{第 0 章（续）　预备知识}{诺特局部环中的维数与深度}
\interfootnotelinepenalty=10000
"""+body.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r167:0:')+'\n'
