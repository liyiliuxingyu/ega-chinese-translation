"""IV.1 Chapter 0, 21.9.7 to 21.9.8."""
import re
from delta import apply


def revise(book):
    return apply(book,'r435')


def reader(book):
    a=book.index(r'\egas{21.9.7}{注}')
    b=book.index(r'% END continuations/iv0_21_9c.tex',a)
    a=book.rindex(r'\src{',0,a)
    body=book[a:b].strip()
    assert body.count(r'\egap{')+body.count(r'\egas{')==2
    assert body.count(r'\tag{')==1
    assert body.count(r'\begin{tikzcd}')==0

    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r435:0:'+(m[1] or m[2])+'}{}',body)
    return '\\raggedbottom\n'+r"""
\hypertarget{orig:IV.1:181}{}
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}
\setcounter{section}{21}
\setcounter{subsection}{9}
\markboth{第 0 章（续）　预备知识}{特征 $p$ 的环中的微分}
\interfootnotelinepenalty=10000
"""+body.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r435:0:')+'\n'
