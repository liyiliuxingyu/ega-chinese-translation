"""IV.1 Chapter 0, 21.4."""
import re
from delta import apply


def revise(book):
    return apply(book,'r403')


def reader(book):
    a=book.index(r'\subsection{域扩张的情形}')
    b=book.index(r'% END continuations/iv0_21_4.tex',a)

    body=book[a:b].strip()
    assert body.count(r'\egap{')+body.count(r'\egas{')==9
    assert body.count(r'\tag{')==2
    assert body.count(r'\begin{tikzcd}')==0

    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r403:0:'+(m[1] or m[2])+'}{}',body)
    return '\\raggedbottom\n'+r"""
\hypertarget{orig:IV.1:162}{}
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}
\setcounter{section}{21}
\setcounter{subsection}{3}
\markboth{第 0 章（续）　预备知识}{特征 $p$ 的环中的微分}
\interfootnotelinepenalty=10000
"""+body.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r403:0:')+'\n'
