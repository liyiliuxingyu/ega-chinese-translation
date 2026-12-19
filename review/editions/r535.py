"""IV.1 Chapter 0, 23.2.8–23.2.10."""
import re
from delta import apply


def revise(book):
    return apply(book,'r535')


def reader(book):
    a=book.index(r'\egas{23.2.8}{注}')
    b=book.index(r'% END continuations/iv0_23_2.tex',a)
    a=book.rindex(r'\src{',0,a)
    body=book[a:b].strip()
    assert body.count(r'\egap{')+body.count(r'\egas{')==3
    assert body.count(r'\tag{')==0
    assert body.count(r'\begin{tikzcd}')==0

    body=body.replace("因 $A'$ 是无挠",r"\newpage 因 $A'$ 是无挠")
    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r535:0:'+(m[1] or m[2])+'}{}',body)
    return '\\raggedbottom\n'+r"""
\hypertarget{orig:IV.1:220}{}
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}
\setcounter{section}{23}
\setcounter{subsection}{2}
\markboth{第 0 章（续）　预备知识}{日本环}
\interfootnotelinepenalty=10000
"""+body.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r535:0:')+'\n'
