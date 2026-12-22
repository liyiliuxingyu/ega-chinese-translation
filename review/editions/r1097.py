"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1097')


def reader(book):
    a=book.index(r'\section{形式光滑性与正则性的微分判据}\hypertarget{heading:0:22}{}')
    b=book.index(r'\src{\hyperlink{orig:IV.1:185}{185}、\hyperlink{orig:IV.1:186}{186}}',a)
    t=book[a:b].strip()

    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r1097:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}\setcounter{section}{21}\setcounter{subsection}{0}
\interfootnotelinepenalty=10000
\markboth{第 0 章（续）　预备知识}{形式光滑性的提升与系数环}
\hypertarget{orig:IV.1:182}{}
""" + t.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r1097:0:')+'\n'
