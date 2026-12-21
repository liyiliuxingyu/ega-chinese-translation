"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r953')


def reader(book):
    a=book.index(r'\subsection{局部同态的情形　存在性与唯一性定理}')
    b=book.index(r'\egas{19.7.2}{定理}',a)
    t=book[a:b].strip()

    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r953:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}\setcounter{section}{19}\setcounter{subsection}{6}
\interfootnotelinepenalty=10000
\markboth{第 0 章（续）　预备知识}{局部同态的形式光滑性}
\hypertarget{orig:IV.1:104}{}
""" + t.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r953:0:')+'\n'
