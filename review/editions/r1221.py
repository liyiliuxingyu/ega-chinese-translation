"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1221')


def reader(book):
    a=book.index(r'\egas{23.2.8}{注}')
    b=book.index(r'% END continuations/iv0_23_2.tex',a)
    t=book[a:b].strip()

    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r1221:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}\setcounter{section}{23}\setcounter{subsection}{2}
\interfootnotelinepenalty=10000
\markboth{第 0 章（续）　预备知识}{高度一素理想的收缩和交}
\hypertarget{orig:IV.1:220}{}\subsection*{23.2　高度一素理想的收缩和交}
""" + t.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r1221:0:')+'\n'
