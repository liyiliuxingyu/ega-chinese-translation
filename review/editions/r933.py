"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r933')


def reader(book):
    a=book.index(r'\subsection{形式光滑性的初步判据}')
    b=book.index(r'% END continuations/iv0_19_4.tex',a)
    t=book[a:b].strip()

    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r933:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}\setcounter{section}{19}\setcounter{subsection}{3}
\interfootnotelinepenalty=10000
\markboth{第 0 章（续）　预备知识}{形式光滑性的初步判据}
\hypertarget{orig:IV.1:86}{}
""" + t.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r933:0:')+'\n'
