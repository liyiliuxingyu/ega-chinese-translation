"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1061')


def reader(book):
    a=book.index(r'\egas{21.5.3}{注}')
    b=book.index(r'% END continuations/iv0_21_5.tex',a)
    t=book[a:b].strip()

    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r1061:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}\setcounter{section}{21}\setcounter{subsection}{5}
\interfootnotelinepenalty=10000
\markboth{第 0 章（续）　预备知识}{代表元域与 Cohen 环提升的唯一性}
\hypertarget{orig:IV.1:166}{}\src{\hyperlink{orig:IV.1:166}{166}}
""" + t.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r1061:0:')+'\n'
