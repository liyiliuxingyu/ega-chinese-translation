"""IV.1 Chapter 0 section 16.5."""
import re
from delta import apply


def revise(book):
    return apply(book,'r171')


def reader(book):
    a=book.index(r'\subsection{Cohen--Macaulay模}')
    b=book.index(r'% END continuations/iv0_16_45.tex',a)
    body=book[a:b].strip()
    assert body.count(r'\egap{')+body.count(r'\egas{')==13
    assert body.count(r'\tag{')==2
    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r171:0:'+(m[1] or m[2])+'}{}',body)
    return '\\raggedbottom\n'+r"""
\hypertarget{orig:IV.1:36}{}
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}
\setcounter{section}{16}
\setcounter{subsection}{4}
\markboth{第 0 章（续）　预备知识}{诺特局部环中的维数与深度}
\interfootnotelinepenalty=10000
"""+body.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r171:0:')+'\n'
