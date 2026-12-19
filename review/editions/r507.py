"""IV.1 Chapter 0, 22.7.1–22.7.2."""
import re
from delta import apply


def revise(book):
    return apply(book,'r507')


def reader(book):
    a=book.index(r'\subsection{Nagata 雅可比判据}')
    b=book.index(r'\egas{22.7.3}{定理}',a)

    body=book[a:b].strip()
    assert body.count(r'\egap{')+body.count(r'\egas{')==3
    assert body.count(r'\tag{')==5
    assert body.count(r'\begin{tikzcd}')==1

    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r507:0:'+(m[1] or m[2])+'}{}',body)
    return '\\raggedbottom\n'+r"""
\hypertarget{orig:IV.1:209}{}
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}
\setcounter{section}{22}
\setcounter{subsection}{6}
\markboth{第 0 章（续）　预备知识}{形式光滑性与正则性的微分判据}
\interfootnotelinepenalty=10000
"""+body.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r507:0:')+'\n'
