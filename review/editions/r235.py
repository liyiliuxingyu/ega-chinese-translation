"""IV.1 Chapter 0, 19.4.6–7."""
import re
from delta import apply


def revise(book):
    return apply(book,'r235')


def reader(book):
    a=book.index(r'\egas{19.4.6}{推论}')
    b=book.index(r'% END continuations/iv0_19_4.tex',a)
    a=book.rindex(r'\src{',0,a)
    body=book[a:b].strip()
    body=body.replace(r'\egas{19.4.7}',r'\newpage\egas{19.4.7}')
    body=body.replace('现在转到一般情形，',r'\newpage 现在转到一般情形，')
    assert body.count(r'\egap{')+body.count(r'\egas{')==2
    assert body.count(r'\tag{')==0
    assert body.count(r'\begin{tikzcd}')==0
    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r235:0:'+(m[1] or m[2])+'}{}',body)
    return '\\raggedbottom\n'+r"""
\hypertarget{orig:IV.1:88}{}
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}
\setcounter{section}{19}
\setcounter{subsection}{4}
\markboth{第 0 章（续）　预备知识}{形式光滑代数与 Cohen 环}
\interfootnotelinepenalty=10000
"""+body.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r235:0:')+'\n'
