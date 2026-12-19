"""IV.1 Chapter 0, 20.6.7–13."""
import re
from delta import apply


def revise(book):
    return apply(book,'r355')


def reader(book):
    a=book.index(r'\egap{20.6.7}')
    b=book.index(r'% END continuations/iv0_20_6a.tex',a)
    a=book.rindex(r'\src{',0,a)
    body=book[a:b].strip()
    assert body.count(r'\egap{')+body.count(r'\egas{')==7
    assert body.count(r'\tag{')==3
    assert body.count(r'\begin{tikzcd}')==1

    body=body.replace(r'\egas{20.6.9}',r'\newpage\egas{20.6.9}')

    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r355:0:'+(m[1] or m[2])+'}{}',body)
    return '\\raggedbottom\n'+r"""
\hypertarget{orig:IV.1:138}{}
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}
\setcounter{section}{20}
\setcounter{subsection}{6}
\markboth{第 0 章（续）　预备知识}{导子与微分}
\interfootnotelinepenalty=10000
"""+body.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r355:0:')+'\n'
