"""IV.1 Chapter 0, 22.2.1 to 22.2.4."""
import re
from delta import apply


def revise(book):
    return apply(book,'r447')


def reader(book):
    a=book.index(r'\subsection{域上形式光滑局部代数的微分刻画}')
    b=book.index(r'\egas{22.2.5}{命题}',a)

    body=book[a:b].strip()
    assert body.count(r'\egap{')+body.count(r'\egas{')==4
    assert body.count(r'\tag{')==2
    assert body.count(r'\begin{tikzcd}')==2

    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r447:0:'+(m[1] or m[2])+'}{}',body)
    return '\\raggedbottom\n'+r"""
\hypertarget{orig:IV.1:186}{}
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}
\setcounter{section}{22}
\setcounter{subsection}{1}
\markboth{第 0 章（续）　预备知识}{形式光滑性与正则性的微分判据}
\interfootnotelinepenalty=10000
"""+body.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r447:0:')+'\n'
