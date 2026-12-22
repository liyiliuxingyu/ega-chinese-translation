"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1085')


def reader(book):
    a=book.index(r'\src{\hyperlink{orig:IV.1:178}{178}、\hyperlink{orig:IV.1:179}{179}')
    b=book.index(r'% END continuations/iv0_21_9b.tex',a)
    t=book[a:b].strip()

    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r1085:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}\setcounter{section}{21}\setcounter{subsection}{9}
\interfootnotelinepenalty=10000
\markboth{第 0 章（续）　预备知识}{形式幂级数的秩差公式}
\subsection*{21.9　形式幂级数环中的完备微分模（续）}
\hypertarget{orig:IV.1:178}{}
""" + t.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r1085:0:')+'\n'
