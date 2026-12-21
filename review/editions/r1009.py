"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1009')


def reader(book):
    a=book.index(r'\subsection{向拓扑环的推广}')
    b=book.index(r'% END continuations/iv0_20_7a.tex',a)
    t=book[a:b].strip()

    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r1009:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}\setcounter{section}{20}\setcounter{subsection}{6}
\interfootnotelinepenalty=10000
\markboth{第 0 章（续）　预备知识}{拓扑环的微分模与形式平展性}
\hypertarget{orig:IV.1:147}{}
""" + t.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r1009:0:')+'\n'
