"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1049')


def reader(book):
    a=book.index(r'\egas{21.3.5}{命题}')
    b=book.index(r'% END continuations/iv0_21_3.tex',a)
    t=book[a:b].strip()

    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r1049:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}\setcounter{section}{21}\setcounter{subsection}{3}
\interfootnotelinepenalty=10000
\markboth{第 0 章（续）　预备知识}{非完美性模的基与换底}
\hypertarget{orig:IV.1:161}{}\src{\hyperlink{orig:IV.1:161}{161}、\hyperlink{orig:IV.1:162}{162}}
""" + t.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r1049:0:')+'\n'
