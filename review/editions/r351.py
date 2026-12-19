"""IV.1 Chapter 0, 20.6.1–6."""
import re
from delta import apply


def revise(book):
    return apply(book,'r351')


def reader(book):
    a=book.index(r'\subsection{非完美性模与特征同态}')
    b=book.index(r'\egap{20.6.7}',a)

    body=book[a:b].strip()
    assert body.count(r'\egap{')+body.count(r'\egas{')==6
    assert body.count(r'\tag{')==12
    assert body.count(r'\begin{tikzcd}')==3

    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r351:0:'+(m[1] or m[2])+'}{}',body)
    return '\\raggedbottom\n'+r"""
\hypertarget{orig:IV.1:136}{}
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}
\setcounter{section}{20}
\setcounter{subsection}{5}
\markboth{第 0 章（续）　预备知识}{导子与微分}
\interfootnotelinepenalty=10000
"""+body.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r351:0:')+'\n'
