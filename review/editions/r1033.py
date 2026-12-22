"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1033')


def reader(book):
    a=book.index(r'\src{\hyperlink{orig:IV.1:156}{156}、\hyperlink{orig:IV.1:157}{157}}')
    b=book.index(r'% END continuations/iv0_21_1.tex',a)
    t=book[a:b].strip()

    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r1033:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}\setcounter{section}{21}\setcounter{subsection}{1}
\interfootnotelinepenalty=10000
\markboth{第 0 章（续）　预备知识}{正特征的生成系与基}
\hypertarget{orig:IV.1:156}{}
""" + t.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r1033:0:')+'\n'
