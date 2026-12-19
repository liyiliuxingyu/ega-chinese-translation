"""IV.1 Chapter 0, 20.5.1–4."""
import re
from delta import apply


def revise(book):
    return apply(book,'r335')


def reader(book):
    a=book.index(r'\subsection{\texorpdfstring{$\Omega^1_{B/A}$}{微分模}的基本函子性质}')
    b=book.index(r'\egas{20.5.5}{命题}',a)

    body=book[a:b].strip()
    assert body.count(r'\egap{')+body.count(r'\egas{')==4
    assert body.count(r'\tag{')==16
    assert body.count(r'\begin{tikzcd}')==12

    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r335:0:'+(m[1] or m[2])+'}{}',body)
    return '\\raggedbottom\n'+r"""

\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}
\setcounter{section}{20}
\setcounter{subsection}{4}
\markboth{第 0 章（续）　预备知识}{导子与微分}
\interfootnotelinepenalty=10000
"""+body.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r335:0:')+'\n'
