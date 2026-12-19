"""IV.1 Chapter 0, 19.8.1–3."""
import re
from delta import apply


def revise(book):
    return apply(book,'r299')


def reader(book):
    a=book.index(r'\subsection{Cohen 代数与\texorpdfstring{$p$}{p}-环及其在完备局部环结构上的应用}')
    b=book.index(r'\egas{19.8.4}{定义}',a)
    body=book[a:b].strip()
    assert body.count(r'\egap{')+body.count(r'\egas{')==3
    assert body.count(r'\tag{')==0
    assert body.count(r'\begin{tikzcd}')==0
    body=body.replace(r'\egas{19.8.3}',r'\newpage\egas{19.8.3}')
    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r299:0:'+(m[1] or m[2])+'}{}',body)
    return '\\raggedbottom\n'+r"""
\hypertarget{orig:IV.1:109}{}
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}
\setcounter{section}{19}
\setcounter{subsection}{7}
\markboth{第 0 章（续）　预备知识}{形式光滑代数与 Cohen 环}
\interfootnotelinepenalty=10000
"""+body.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r299:0:')+'\n'
