"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1177')


def reader(book):
    a=book.index(r'\egas{22.6.9}{注}')
    b=book.index(r'\subsection{Nagata 雅可比判据}',a)
    t=book[a:b].strip()
    t=t[:t.index('% END continuations/iv0_22_6.tex')].strip()
    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r1177:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}\setcounter{section}{22}\setcounter{subsection}{6}
\interfootnotelinepenalty=10000
\markboth{第 0 章（续）　预备知识}{系数域不受限制时的判据}
\hypertarget{orig:IV.1:208}{}\subsection*{22.6　系数域不受限制时的判据}
""" + t.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r1177:0:')+'\n'
