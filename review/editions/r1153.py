"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1153')


def reader(book):
    a=book.index(r'\egap{22.5.5}')
    b=book.index(r'现在可以证明（\hyperlink{new:0-IV:19.6.5}{19.6.5}）的逆命题。',a)
    t=book[a:b].strip()
    t=t[:t.rfind(r'\src{')].rstrip()
    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r1153:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}\setcounter{section}{22}\setcounter{subsection}{5}
\interfootnotelinepenalty=10000
\markboth{第 0 章（续）　预备知识}{纯不可分扩张下的余切空间}
\hypertarget{orig:IV.1:203}{}\subsection*{22.5　纯不可分扩张下的余切空间}
""" + t.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r1153:0:')+'\n'
