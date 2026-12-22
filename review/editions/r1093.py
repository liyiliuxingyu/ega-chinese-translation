"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1093')


def reader(book):
    a=book.index(r'\egas{21.9.8}{命题}')
    b=book.index(r'% END continuations/iv0_21_9c.tex',a)
    t=book[a:b].strip()

    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r1093:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}\setcounter{section}{21}\setcounter{subsection}{9}
\interfootnotelinepenalty=10000
\markboth{第 0 章（续）　预备知识}{秩不等式取等号的子域}
\subsection*{21.9　形式幂级数环中的完备微分模（续）}
\hypertarget{orig:IV.1:181}{}\src{\hyperlink{orig:IV.1:181}{181}、\hyperlink{orig:IV.1:182}{182}}
""" + t.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r1093:0:')+'\n'
