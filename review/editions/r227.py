"""IV.1 Chapter 0 section 19.3.10–12."""
import re
from delta import apply


def revise(book):
    return apply(book,'r227')


def reader(book):
    a=book.index(r'\egas{19.3.10}{命题}')
    b=book.index(r'% END continuations/iv0_19_23.tex',a)
    a=book.rindex(r'\src{',0,a)
    body=book[a:b].strip()
    assert body.count(r'\egap{')+body.count(r'\egas{')==5
    assert body.count(r'\tag{')==0
    assert body.count(r'\begin{tikzcd}')==3
    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r227:0:'+(m[1] or m[2])+'}{}',body)
    return '\\raggedbottom\n'+r"""
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}
\setcounter{section}{19}
\setcounter{subsection}{3}
\markboth{第 0 章（续）　预备知识}{形式光滑代数与 Cohen 环}
\interfootnotelinepenalty=10000
"""+body.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r227:0:')+'\n'
