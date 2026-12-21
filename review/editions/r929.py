"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r929')


def reader(book):
    a=book.index(r'\egas{19.3.6}{命题}')
    b=book.index(r'% END continuations/iv0_19_23.tex',a)
    t=book[a:b].strip()

    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r929:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}\setcounter{section}{19}\setcounter{subsection}{3}
\interfootnotelinepenalty=10000
\markboth{第 0 章（续）　预备知识}{完备化与连续提升}
\hypertarget{orig:IV.1:83}{}
""" + t.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r929:0:')+'\n'
