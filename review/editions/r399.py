"""IV.1 Chapter 0, 21.3."""
import re
from delta import apply


def revise(book):
    return apply(book,'r399')


def reader(book):
    a=book.index(r'\subsection{\texorpdfstring{$p$-基与非完美性模}{p-基与非完美性模}}')
    b=book.index(r'% END continuations/iv0_21_3.tex',a)

    body=book[a:b].strip()
    assert body.count(r'\egap{')+body.count(r'\egas{')==6
    assert body.count(r'\tag{')==14
    assert body.count(r'\begin{tikzcd}')==3

    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r399:0:'+(m[1] or m[2])+'}{}',body)
    return '\\raggedbottom\n'+r"""
\hypertarget{orig:IV.1:160}{}
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}
\setcounter{section}{21}
\setcounter{subsection}{2}
\markboth{第 0 章（续）　预备知识}{特征 $p$ 的环中的微分}
\interfootnotelinepenalty=10000
"""+body.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r399:0:')+'\n'
