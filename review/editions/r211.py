"""IV.1 Chapter 0 section 19.1."""
import re
from delta import apply


def revise(book):
    return apply(book,'r211')


def reader(book):
    a=book.index(r'\subsection{形式满态射与形式单态射}')
    b=book.index(r'\egas{19.1.9}{命题}',a)
    body=book[a:b].strip()
    assert body.count(r'\egap{')+body.count(r'\egas{')==8
    assert body.count(r'\tag{')==0
    assert body.count(r'\begin{tikzcd}')==4
    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r211:0:'+(m[1] or m[2])+'}{}',body)
    return '\\raggedbottom\n'+r"""
\hypertarget{orig:IV.1:71}{}
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}
\setcounter{section}{19}
\setcounter{subsection}{0}
\markboth{第 0 章（续）　预备知识}{形式光滑代数与 Cohen 环}
\interfootnotelinepenalty=10000
"""+body.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r211:0:')+'\n'
