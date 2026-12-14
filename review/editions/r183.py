"""IV.1 Chapter 0 section 17.3."""
import re
from delta import apply


def revise(book):
    return apply(book,'r183')


def reader(book):
    a=book.index(r'\subsection{正则环的上同调理论}')
    b=book.index(r'% END continuations/iv0_17_3.tex',a)
    body=book[a:b].strip()
    assert body.count(r'\egap{')+body.count(r'\egas{')==13
    assert body.count(r'\tag{')==7
    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r183:0:'+(m[1] or m[2])+'}{}',body)
    return '\\raggedbottom\n'+r"""
\hypertarget{orig:IV.1:46}{}
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}
\setcounter{section}{17}
\setcounter{subsection}{2}
\markboth{第 0 章（续）　预备知识}{正则环}
\interfootnotelinepenalty=10000
"""+body.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r183:0:')+'\n'
