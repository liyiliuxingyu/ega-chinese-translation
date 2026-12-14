"""IV.1 Chapter 0 section 18.4."""
import re
from delta import apply


def revise(book):
    return apply(book,'r199')


def reader(book):
    a=book.index(r'\subsection{代数的扩张}')
    b=book.index(r'% END continuations/iv0_18_4.tex',a)
    body=book[a:b].strip()
    assert body.count(r'\egap{')+body.count(r'\egas{')==6
    assert body.count(r'\tag{')==6
    assert body.count(r'\begin{tikzcd}')==0
    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r199:0:'+(m[1] or m[2])+'}{}',body)
    return '\\raggedbottom\n'+r"""
\hypertarget{orig:IV.1:64}{}
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}
\setcounter{section}{18}
\setcounter{subsection}{3}
\markboth{第 0 章（续）　预备知识}{代数扩张的补充知识}
\interfootnotelinepenalty=10000
"""+body.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r199:0:')+'\n'
