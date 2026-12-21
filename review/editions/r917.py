"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r917')


def reader(book):
    a=book.index(r'\src{\hyperlink{orig:IV.1:74}')
    b=book.index(r'% END continuations/iv0_19_01.tex',a)
    t=book[a:b].strip()

    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r917:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}\setcounter{section}{19}\setcounter{subsection}{1}
\interfootnotelinepenalty=10000
\markboth{第 0 章（续）　预备知识}{左逆的检验与形式右逆}
\hypertarget{orig:IV.1:74}{}
""" + t.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r917:0:')+'\n'
