"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1089')


def reader(book):
    a=book.index(r'\egas{21.9.7}{注}')
    b=book.index(r'\egas{21.9.8}{命题}',a)
    t=book[a:b].strip()

    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r1089:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}\setcounter{section}{21}\setcounter{subsection}{9}
\interfootnotelinepenalty=10000
\markboth{第 0 章（续）　预备知识}{常数域的次数与秩差的最小值}
\subsection*{21.9　形式幂级数环中的完备微分模（续）}
\hypertarget{orig:IV.1:181}{}\src{\hyperlink{orig:IV.1:181}{181}}
""" + t.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r1089:0:')+'\n'
