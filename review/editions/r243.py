"""IV.1 Chapter 0, 19.5.4.2–19.5.5."""
import re
from delta import apply


def revise(book):
    return apply(book,'r243')


def reader(book):
    a=book.index(r'\egap{19.5.4.2}')
    b=book.index(r'% END continuations/iv0_19_5a.tex',a)
    a=book.rindex(r'\src{',0,a)
    body=book[a:b].strip()
    for marker in (r'\egap{19.5.4.4}',r'\egas{19.5.5}'):
        body=body.replace(marker,r'\newpage'+marker)
    assert body.count(r'\egap{')+body.count(r'\egas{')==4
    assert body.count(r'\tag{')==0
    assert body.count(r'\begin{tikzcd}')==0
    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r243:0:'+(m[1] or m[2])+'}{}',body)
    return '\\raggedbottom\n'+r"""
\hypertarget{orig:IV.1:92}{}
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}
\setcounter{section}{19}
\setcounter{subsection}{5}
\markboth{第 0 章（续）　预备知识}{形式光滑代数与 Cohen 环}
\interfootnotelinepenalty=10000
"""+body.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r243:0:')+'\n'
