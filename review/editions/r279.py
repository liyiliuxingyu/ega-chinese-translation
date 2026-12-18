"""IV.1 Chapter 0, 19.7.1–19.7.1.1."""
import re
from delta import apply


def revise(book):
    return apply(book,'r279')


def reader(book):
    a=book.index(r'\subsection{局部同态的情形　存在性与唯一性定理}')
    b=book.index(r'\egas{19.7.1.2}{引理}',a)
    body=book[a:b].strip()
    assert body.count(r'\egap{')+body.count(r'\egas{')==2
    body=body.replace('由于 $B_0$ 为形式光滑的',r'\newpage'+'\n由于 $B_0$ 为形式光滑的')
    assert body.count(r'\tag{')==0
    assert body.count(r'\begin{tikzcd}')==0
    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r279:0:'+(m[1] or m[2])+'}{}',body)
    return '\\raggedbottom\n'+r"""
\hypertarget{orig:IV.1:104}{}
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}
\setcounter{section}{19}
\setcounter{subsection}{6}
\markboth{第 0 章（续）　预备知识}{形式光滑代数与 Cohen 环}
\interfootnotelinepenalty=10000
"""+body.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r279:0:')+'\n'
