"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1157')


def reader(book):
    a=book.index(r'现在可以证明（\hyperlink{new:0-IV:19.6.5}{19.6.5}）的逆命题。')
    b=book.index(r'\hypertarget{orig:IV.1:205}{}（ii）推论',a)
    t=book[a:b].strip()

    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r1157:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}\setcounter{section}{22}\setcounter{subsection}{5}
\interfootnotelinepenalty=10000
\markboth{第 0 章（续）　预备知识}{几何正则性与有限子扩张}
\hypertarget{orig:IV.1:204}{}\subsection*{22.5　几何正则性与有限子扩张}
""" + t.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r1157:0:')+'\n'
