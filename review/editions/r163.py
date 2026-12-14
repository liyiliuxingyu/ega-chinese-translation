"""IV.1 Chapter 0 section 16.3."""
import re
from delta import apply


def revise(book):
    return apply(book,'r163')


def reader(book):
    a=book.index(r'\subsection{诺特局部环中的参数系}')
    b=book.index(r'% END continuations/iv0_16_3.tex',a)
    body=book[a:b].strip()
    assert body.count(r'\egap{')+body.count(r'\egas{')==10
    assert body.count(r'\tag{')==4
    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r163:0:'+(m[1] or m[2])+'}{}',body)
    return '\\raggedbottom\n'+r"""
\hypertarget{orig:IV.1:28}{}
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}
\setcounter{section}{16}
\setcounter{subsection}{2}
\markboth{第 0 章（续）　预备知识}{诺特局部环中的维数与深度}
\interfootnotelinepenalty=10000
"""+body.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r163:0:')+'\n'
