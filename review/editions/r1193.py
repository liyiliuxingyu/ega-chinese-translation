"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1193')


def reader(book):
    a=book.index(r'\section{日本环}')
    b=book.index(r'\egas{23.1.3}{定理（Tate）}',a)
    t=book[a:b].strip().replace(r'、\hyperlink{orig:IV.1:215}{215}', '', 1)

    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r1193:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}\setcounter{section}{22}\setcounter{subsection}{0}
\interfootnotelinepenalty=10000
\markboth{第 0 章（续）　预备知识}{日本环与诺特性}
\hypertarget{orig:IV.1:213}{}
""" + t.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r1193:0:')+'\n'
