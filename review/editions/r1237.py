"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1237')


def reader(book):
    a=book.index(r'\hypertarget{orig:IV.1:228}{}')
    b=book.index(r'% END continuations/v28_iv1_intro_1_2.tex',a)
    t=book[a:b].strip()

    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r1237:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-1}
\setcounter{chapter}{4}\setcounter{section}{1}\setcounter{subsection}{2}
\interfootnotelinepenalty=10000
\markboth{第四章　概形与概形态射的局部研究}{拟分离性的开覆盖判据}
\subsection*{1.2　拟分离性的开覆盖判据}
""" + t.replace(r'\hyperlink{new:IV-1:',r'\hyperlink{r1237:0:')+'\n'
