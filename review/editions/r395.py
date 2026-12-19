"""IV.1 Chapter 0, 21.2."""
import re
from delta import apply


def revise(book):
    return apply(book,'r395')


def reader(book):
    a=book.index(r'\subsection{\texorpdfstring{$p$-基与形式光滑性}{p-基与形式光滑性}}')
    b=book.index(r'% END continuations/iv0_21_2.tex',a)

    body=book[a:b].strip()
    assert body.count(r'\egap{')+body.count(r'\egas{')==8
    assert body.count(r'\tag{')==5
    assert body.count(r'\begin{tikzcd}')==1

    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r395:0:'+(m[1] or m[2])+'}{}',body)
    return '\\raggedbottom\n'+r"""
\hypertarget{orig:IV.1:157}{}
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}
\setcounter{section}{21}
\setcounter{subsection}{1}
\markboth{第 0 章（续）　预备知识}{特征 $p$ 的环中的微分}
\interfootnotelinepenalty=10000
"""+body.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r395:0:')+'\n'
