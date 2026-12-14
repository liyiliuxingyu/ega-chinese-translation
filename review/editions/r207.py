"""IV.1 Chapter 0 section 19.0."""
import re
from delta import apply


def revise(book):
    return apply(book,'r207')


def reader(book):
    a=book.index(r'\section{形式光滑代数与 Cohen 环}')
    b=book.index(r'\subsection{形式满态射与形式单态射}',a)
    body=book[a:b].strip()
    assert body.count(r'\egap{')+body.count(r'\egas{')==3
    assert body.count(r'\tag{')==0
    assert body.count(r'\begin{tikzcd}')==0
    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r207:0:'+(m[1] or m[2])+'}{}',body)
    return '\\raggedbottom\n'+r"""
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}
\setcounter{section}{18}
\markboth{第 0 章（续）　预备知识}{形式光滑代数与 Cohen 环}
\interfootnotelinepenalty=10000
"""+body.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r207:0:')+'\n'
