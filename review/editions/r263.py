"""IV.1 Chapter 0, 19.5.6.8–19.5.8."""
import re
from delta import apply


def revise(book):
    return apply(book,'r263')


def reader(book):
    a=book.index(r'\egap{19.5.6.8}')
    b=book.index(r'% END continuations/iv0_19_5b.tex',a)
    a=book.rindex(r'\src{',0,a)
    body=book[a:b].strip()
    assert body.count(r'\egap{')+body.count(r'\egas{')==3
    assert body.count(r'\tag{')==2
    assert body.count(r'\begin{tikzcd}')==1
    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r263:0:'+(m[1] or m[2])+'}{}',body)
    return '\\raggedbottom\n'+r"""
\hypertarget{orig:IV.1:98}{}
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}
\setcounter{section}{19}
\setcounter{subsection}{5}
\markboth{第 0 章（续）　预备知识}{形式光滑代数与 Cohen 环}
\interfootnotelinepenalty=10000
"""+body.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r263:0:')+'\n'
