"""IV.1 Chapter 0, 22.2.5 to 22.2.6."""
import re
from delta import apply


def revise(book):
    return apply(book,'r451')


def reader(book):
    a=book.index(r'\egas{22.2.5}{命题}')
    b=book.index(r'% END continuations/iv0_22_2a.tex',a)
    a=book.rindex(r'\src{',0,a)
    body=book[a:b].strip()
    assert body.count(r'\egap{')+body.count(r'\egas{')==3
    assert body.count(r'\tag{')==1
    assert body.count(r'\begin{tikzcd}')==3

    body=body.replace(r'\egas{22.2.6}',r'\newpage\egas{22.2.6}')
    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r451:0:'+(m[1] or m[2])+'}{}',body)
    return '\\raggedbottom\n'+r"""
\hypertarget{orig:IV.1:187}{}
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}
\setcounter{section}{22}
\setcounter{subsection}{2}
\markboth{第 0 章（续）　预备知识}{形式光滑性与正则性的微分判据}
\interfootnotelinepenalty=10000
"""+body.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r451:0:')+'\n'
