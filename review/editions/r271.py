"""IV.1 Chapter 0, 19.6.4–19.6.5.2."""
import re
from delta import apply


def revise(book):
    return apply(book,'r271')


def reader(book):
    a=book.index(r'\egas{19.6.4}{定理}')
    b=book.index(r'某些情形下，可以将（19.6.5）加强如下。',a)
    a=book.rindex(r'\src{',0,a)
    body=book[a:b].strip()
    assert body.count(r'\egap{')+body.count(r'\egas{')==4
    assert body.count(r'\tag{')==0
    assert body.count(r'\begin{tikzcd}')==0
    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r271:0:'+(m[1] or m[2])+'}{}',body)
    return '\\raggedbottom\n'+r"""
\hypertarget{orig:IV.1:102}{}
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}
\setcounter{section}{19}
\setcounter{subsection}{6}
\markboth{第 0 章（续）　预备知识}{形式光滑代数与 Cohen 环}
\interfootnotelinepenalty=10000
"""+body.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r271:0:')+'\n'
