"""IV.1 Chapter 0 section 18.3."""
import re
from delta import apply


def revise(book):
    return apply(book,'r195')


def reader(book):
    a=book.index(r'\subsection{\texorpdfstring{$A$}{A}-扩张类的群}')
    b=book.index(r'% END continuations/iv0_18_3.tex',a)
    body=book[a:b].strip()
    assert body.count(r'\egap{')+body.count(r'\egas{')==8
    assert body.count(r'\tag{')==11
    assert body.count(r'\begin{tikzcd}')==8
    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r195:0:'+(m[1] or m[2])+'}{}',body)
    return '\\raggedbottom\n'+r"""
\hypertarget{orig:IV.1:59}{}
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}
\setcounter{section}{18}
\setcounter{subsection}{2}
\markboth{第 0 章（续）　预备知识}{代数扩张的补充知识}
\interfootnotelinepenalty=10000
"""+body.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r195:0:')+'\n'
