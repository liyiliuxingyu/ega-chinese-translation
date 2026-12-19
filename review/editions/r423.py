"""IV.1 Chapter 0, 21.8.4–21.8.8."""
import re
from delta import apply


def revise(book):
    return apply(book,'r423')


def reader(book):
    a=book.index(r'\egas{21.8.4}{推论}')
    b=book.index(r'% END continuations/iv0_21_8.tex',a)
    a=book.rindex(r'\src{',0,a)
    body=book[a:b].strip()
    assert body.count(r'\egap{')+body.count(r'\egas{')==7
    assert body.count(r'\tag{')==2
    assert body.count(r'\begin{tikzcd}')==0

    body=body.replace(r'\egas{21.8.8.3}',r'\newpage\egas{21.8.8.3}')
    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r423:0:'+(m[1] or m[2])+'}{}',body)
    return '\\raggedbottom\n'+r"""

\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}
\setcounter{section}{21}
\setcounter{subsection}{8}
\markboth{第 0 章（续）　预备知识}{特征 $p$ 的环中的微分}
\interfootnotelinepenalty=10000
"""+body.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r423:0:')+'\n'
