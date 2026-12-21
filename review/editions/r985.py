"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r985')


def reader(book):
    a=book.index(r'\subsection{\texorpdfstring{$\Omega^1_{B/A}$}{微分模}的基本函子性质}')
    b=book.index(r'\egas{20.5.7}{定理}',a)
    t=book[a:b].strip()

    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r985:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}\setcounter{section}{20}\setcounter{subsection}{4}
\interfootnotelinepenalty=10000
\markboth{第 0 章（续）　预备知识}{微分模的函子性质和换底}

""" + t.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r985:0:')+'\n'
