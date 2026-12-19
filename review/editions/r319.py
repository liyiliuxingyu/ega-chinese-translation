"""IV.1 Chapter 0, 20.2."""
import re
from delta import apply


def revise(book):
    return apply(book,'r319')


def reader(book):
    a=book.index(r'\subsection{导子的函子性质}')
    b=book.index(r'% END continuations/iv0_20_12.tex',a)

    body=book[a:b].strip()
    assert body.count(r'\egap{')+body.count(r'\egas{')==5
    assert body.count(r'\tag{')==7
    assert body.count(r'\begin{tikzcd}')==4

    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r319:0:'+(m[1] or m[2])+'}{}',body)
    return '\\raggedbottom\n'+r"""

\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}
\setcounter{section}{20}
\setcounter{subsection}{1}
\markboth{第 0 章（续）　预备知识}{导子与微分}
\interfootnotelinepenalty=10000
"""+body.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r319:0:')+'\n'
