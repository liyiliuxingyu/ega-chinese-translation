"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1105')


def reader(book):
    a=book.index(r'\subsection{域上形式光滑局部代数的微分刻画}\hypertarget{heading:0:22.2}{}')
    b=book.index(r'\egap{22.2.4}',a)
    t=book[a:b].strip()
    t=t.replace(r'、\hyperlink{orig:IV.1:187}{187}','')
    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r1105:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}\setcounter{section}{22}\setcounter{subsection}{1}
\interfootnotelinepenalty=10000
\markboth{第 0 章（续）　预备知识}{完备化以前和以后的左逆}
\hypertarget{orig:IV.1:186}{}
""" + t.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r1105:0:')+'\n'
