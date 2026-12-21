"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r957')


def reader(book):
    a=book.index(r'\egas{19.7.2}{定理}')
    b=book.index(r'% END continuations/iv0_19_7.tex',a)
    t=book[a:b].strip()

    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r957:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}\setcounter{section}{19}\setcounter{subsection}{7}
\interfootnotelinepenalty=10000
\markboth{第 0 章（续）　预备知识}{指定同构的提升与存在性}
\hypertarget{orig:IV.1:108}{}\src{\hyperlink{orig:IV.1:108}{108}、\hyperlink{orig:IV.1:109}{109}}
""" + t.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r957:0:')+'\n'
