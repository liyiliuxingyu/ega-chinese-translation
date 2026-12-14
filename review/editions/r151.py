"""IV.1 Chapter 0 section 15.2."""
import re
from delta import apply


def revise(book):
    return apply(book,'r151')


def reader(book):
    a=book.index(r'\subsection{\texorpdfstring{$\F$}{F}-正则序列}')
    b=book.index('% END text/ch0_15b.tex',a)
    body=book[a:b].strip()
    assert body.count(r'\egap{')+body.count(r'\egas{')==5
    assert body.count(r'\tag{')==2
    body=body.replace(r'\hypertarget{orig:IV.1:22}{}',r'\clearpage\hypertarget{orig:IV.1:22}{}')
    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r151:0:'+(m[1] or m[2])+'}{}',body)
    return '\\raggedbottom\n'+r"""
\hypertarget{orig:IV.1:20}{}
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}
\setcounter{section}{15}
\setcounter{subsection}{1}
\markboth{第 0 章（续）　预备知识}{正则序列与拟正则序列}
\interfootnotelinepenalty=10000
"""+body.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r151:0:')+'\n'
