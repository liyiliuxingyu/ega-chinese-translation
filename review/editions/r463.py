"""IV.1 Chapter 0, 22.4.1 to 22.4.4.7."""
import re
from delta import apply


def revise(book):
    return apply(book,'r463')


def reader(book):
    a=book.index(r'\subsection{关于极大理想平方为零的局部环的有限扩张的预备结果}')
    b=book.index(r'% END continuations/iv0_22_4a.tex',a)

    body=book[a:b].strip()
    assert body.count(r'\egap{')+body.count(r'\egas{')==6
    assert body.count(r'\tag{')==7
    assert body.count(r'\begin{tikzcd}')==1

    for marker in (r'\hypertarget{orig:IV.1:194}{}',r'\egas{22.4.4.7}'):
        body=body.replace(marker,r'\newpage'+marker)
    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r463:0:'+(m[1] or m[2])+'}{}',body)
    return '\\raggedbottom\n'+r"""
\hypertarget{orig:IV.1:193}{}
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}
\setcounter{section}{22}
\setcounter{subsection}{3}
\markboth{第 0 章（续）　预备知识}{形式光滑性与正则性的微分判据}
\interfootnotelinepenalty=10000
"""+body.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r463:0:')+'\n'
