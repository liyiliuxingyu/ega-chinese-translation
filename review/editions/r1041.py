"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1041')


def reader(book):
    a=book.index(r'\hypertarget{orig:IV.1:159}{}')
    b=book.index(r'% END continuations/iv0_21_2.tex',a)
    t=book[a:b].strip()

    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r1041:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}\setcounter{section}{21}\setcounter{subsection}{2}
\interfootnotelinepenalty=10000
\markboth{第 0 章（续）　预备知识}{相对 Frobenius 同态与形式光滑性}
\src{\hyperlink{orig:IV.1:159}{159}、\hyperlink{orig:IV.1:160}{160}}
""" + t.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r1041:0:')+'\n'
