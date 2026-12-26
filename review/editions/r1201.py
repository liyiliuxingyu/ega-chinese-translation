"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1201')


def reader(book):
    a=book.index(r'\src{\hyperlink{orig:IV.1:215}{215}、\hyperlink{orig:IV.1:216}{216}、\hyperlink{orig:IV.1:217}{217}}')
    b=book.index(r'\egas{23.1.7}{命题}',a)
    t=book[a:b].strip()
    t=t.replace(r'、\hyperlink{orig:IV.1:217}{217}', '', 1)
    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r1201:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}\setcounter{section}{23}\setcounter{subsection}{1}
\interfootnotelinepenalty=10000
\markboth{第 0 章（续）　预备知识}{完备局部整环与整闭包}
\hypertarget{orig:IV.1:215}{}\subsection*{23.1　完备局部整环与整闭包}
""" + t.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r1201:0:')+'\n'
