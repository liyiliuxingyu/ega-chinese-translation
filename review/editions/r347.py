"""IV.1 Chapter 0, 20.5.12–15."""
import re
from delta import apply


def revise(book):
    return apply(book,'r347')


def reader(book):
    a=book.index(r'\egas{20.5.12}{定理}')
    b=book.index(r'% END continuations/iv0_20_5.tex',a)
    a=book.rindex(r'\src{',0,a)
    body=book[a:b].strip()
    assert body.count(r'\egap{')+body.count(r'\egas{')==4
    assert body.count(r'\tag{')==7
    assert body.count(r'\begin{tikzcd}')==1

    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r347:0:'+(m[1] or m[2])+'}{}',body)
    return '\\raggedbottom\n'+r"""
\hypertarget{orig:IV.1:133}{}
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}
\setcounter{section}{20}
\setcounter{subsection}{5}
\markboth{第 0 章（续）　预备知识}{导子与微分}
\interfootnotelinepenalty=10000
"""+body.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r347:0:')+'\n'
