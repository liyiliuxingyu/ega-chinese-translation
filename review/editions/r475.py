"""IV.1 Chapter 0, 22.4.8."""
import re
from delta import apply


def revise(book):
    return apply(book,'r475')


def reader(book):
    a=book.index(r'\egas{22.4.8}{注}')
    b=book.index(r'% END continuations/iv0_22_4b.tex',a)
    a=book.rindex(r'\src{',0,a)
    body=book[a:b].strip()
    assert body.count(r'\egap{')+body.count(r'\egas{')==1
    assert body.count(r'\tag{')==4
    assert body.count(r'\begin{tikzcd}')==0

    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r475:0:'+(m[1] or m[2])+'}{}',body)
    return '\\raggedbottom\n'+r"""
\hypertarget{orig:IV.1:200}{}
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}
\setcounter{section}{22}
\setcounter{subsection}{4}
\markboth{第 0 章（续）　预备知识}{形式光滑性与正则性的微分判据}
\interfootnotelinepenalty=10000
"""+body.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r475:0:')+'\n'
