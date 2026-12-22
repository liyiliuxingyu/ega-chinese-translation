"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1101')


def reader(book):
    a=book.index(r'\src{\hyperlink{orig:IV.1:185}{185}、\hyperlink{orig:IV.1:186}{186}}')
    b=book.index(r'% END continuations/iv0_22_1.tex',a)
    t=book[a:b].strip()

    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r1101:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}\setcounter{section}{22}\setcounter{subsection}{1}
\interfootnotelinepenalty=10000
\markboth{第 0 章（续）　预备知识}{阿廷局部环上的提升检验}
\subsection*{22.1　形式光滑性的提升（续）}
""" + t.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r1101:0:')+'\n'
