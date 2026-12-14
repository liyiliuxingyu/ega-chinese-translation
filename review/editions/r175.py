"""IV.1 Chapter 0 section 17.1."""
import re
from delta import apply


def revise(book):
    return apply(book,'r175')


def reader(book):
    a=book.index(r'\section{正则环}')
    b=book.index(r'% END continuations/iv0_17_1.tex',a)
    body=book[a:b].strip()
    assert body.count(r'\egap{')+body.count(r'\egas{')==9
    assert body.count(r'\tag{')==3
    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r175:0:'+(m[1] or m[2])+'}{}',body)
    return '\\raggedbottom\n'+r"""
\hypertarget{orig:IV.1:39}{}
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}
\setcounter{section}{16}
\markboth{第 0 章（续）　预备知识}{正则环}
\interfootnotelinepenalty=10000
"""+body.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r175:0:')+'\n'
