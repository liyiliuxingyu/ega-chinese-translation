"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1081')


def reader(book):
    a=book.index(r'\subsection{形式幂级数环中的完备微分模}\hypertarget{heading:0:21.9}{}')
    b=book.index(r'% END continuations/iv0_21_9a.tex',a)
    t=book[a:b].strip()

    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r1081:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}\setcounter{section}{21}\setcounter{subsection}{8}
\interfootnotelinepenalty=10000
\markboth{第 0 章（续）　预备知识}{幂级数环的完备微分模}
\hypertarget{orig:IV.1:176}{}
""" + t.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r1081:0:')+'\n'
