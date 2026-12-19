"""IV.1 Chapter 0, 21.7."""
import re
from delta import apply


def revise(book):
    return apply(book,'r415')


def reader(book):
    a=book.index(r'\subsection{Cartier 等式}')
    b=book.index(r'% END continuations/iv0_21_7.tex',a)

    body=book[a:b].strip()
    assert body.count(r'\egap{')+body.count(r'\egas{')==5
    assert body.count(r'\tag{')==5
    assert body.count(r'\begin{tikzcd}')==0

    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r415:0:'+(m[1] or m[2])+'}{}',body)
    return '\\raggedbottom\n'+r"""
\hypertarget{orig:IV.1:169}{}
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}
\setcounter{section}{21}
\setcounter{subsection}{6}
\markboth{第 0 章（续）　预备知识}{特征 $p$ 的环中的微分}
\interfootnotelinepenalty=10000
"""+body.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r415:0:')+'\n'
