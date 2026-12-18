"""IV.1 Chapter 0, 19.5.1–19.5.4.1."""
import re
from delta import apply


def revise(book):
    return apply(book,'r239')


def reader(book):
    a=book.index(r'\subsection{形式光滑性与相伴分次环}')
    b=book.index(r'\egap{19.5.4.2}',a)
    body=book[a:b].strip()
    body=body.replace(r'\egas{19.5.3}',r'\newpage\egas{19.5.3}')
    body=body.replace(r'\egap{19.5.4.1}',r'\newpage\egap{19.5.4.1}')
    assert body.count(r'\egap{')+body.count(r'\egas{')==5
    assert body.count(r'\tag{')==2
    assert body.count(r'\begin{tikzcd}')==2
    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r239:0:'+(m[1] or m[2])+'}{}',body)
    return '\\raggedbottom\n'+r"""
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}
\setcounter{section}{19}
\setcounter{subsection}{4}
\markboth{第 0 章（续）　预备知识}{形式光滑代数与 Cohen 环}
\interfootnotelinepenalty=10000
"""+body.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r239:0:')+'\n'
