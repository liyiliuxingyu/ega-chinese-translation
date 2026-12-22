"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1077')


def reader(book):
    a=book.index(r'\src{\hyperlink{orig:IV.1:174}{174}、\hyperlink{orig:IV.1:175}{175}')
    b=book.index(r'% END continuations/iv0_21_8.tex',a)
    t=book[a:b].strip()

    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r1077:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}\setcounter{section}{21}\setcounter{subsection}{8}
\interfootnotelinepenalty=10000
\markboth{第 0 章（续）　预备知识}{子域的交与幂级数的分式域}
\subsection*{21.8　可容许性判据（续）}
""" + t.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r1077:0:')+'\n'
