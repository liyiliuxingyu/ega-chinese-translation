"""IV.1 Chapter 0 section 18.2."""
import re
from delta import apply


def revise(book):
    return apply(book,'r191')


def reader(book):
    a=book.index(r'\subsection{以双模为核的环扩张}')
    b=book.index(r'% END continuations/iv0_18_2.tex',a)
    body=book[a:b].strip()
    assert body.count(r'\egap{')+body.count(r'\egas{')==10
    assert body.count(r'\tag{')==2
    assert body.count(r'\begin{tikzcd}')==14
    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r191:0:'+(m[1] or m[2])+'}{}',body)
    return '\\raggedbottom\n'+r"""
\hypertarget{orig:IV.1:54}{}
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}
\setcounter{section}{18}
\setcounter{subsection}{1}
\markboth{第 0 章（续）　预备知识}{代数扩张的补充知识}
\interfootnotelinepenalty=10000
"""+body.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r191:0:')+'\n'
