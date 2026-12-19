"""IV.1 Chapter 0, 22 introduction, 22.1.1 to 22.1.3."""
import re
from delta import apply


def revise(book):
    return apply(book,'r439')


def reader(book):
    a=book.index(r'\section{形式光滑性与正则性的微分判据}')
    b=book.index(r'\egas{22.1.4}{命题}',a)

    body=book[a:b].strip()
    assert body.count(r'\egap{')+body.count(r'\egas{')==6
    assert body.count(r'\tag{')==2
    assert body.count(r'\begin{tikzcd}')==0

    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r439:0:'+(m[1] or m[2])+'}{}',body)
    return '\\raggedbottom\n'+r"""
\hypertarget{orig:IV.1:182}{}
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}
\setcounter{section}{21}
\setcounter{subsection}{9}
\markboth{第 0 章（续）　预备知识}{形式光滑性与正则性的微分判据}
\interfootnotelinepenalty=10000
"""+body.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r439:0:')+'\n'
