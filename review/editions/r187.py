"""IV.1 Chapter 0 section 18.1."""
import re
from delta import apply


def revise(book):
    return apply(book,'r187')


def reader(book):
    a=book.index(r'\section{代数扩张的补充知识}')
    b=book.index(r'% END continuations/iv0_18_1.tex',a)
    body=book[a:b].strip()
    assert body.count(r'\egap{')+body.count(r'\egas{')==7
    assert body.count(r'\tag{')==3
    assert body.count(r'\begin{tikzcd}')==5
    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r187:0:'+(m[1] or m[2])+'}{}',body)
    return '\\raggedbottom\n'+r"""
\hypertarget{orig:IV.1:51}{}
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}
\setcounter{section}{17}
\markboth{第 0 章（续）　预备知识}{代数扩张的补充知识}
\interfootnotelinepenalty=10000
"""+body.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r187:0:')+'\n'
