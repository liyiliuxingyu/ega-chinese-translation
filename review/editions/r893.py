"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r893')


def reader(book):
    a=book.index(r'\subsection{以双模为核的环扩张}')
    b=book.index(r'% END continuations/iv0_18_2.tex',a)
    t=book[a:b].strip()

    t=t.replace(r'这时就可对交换图',r'\enlargethispage{1pt}这时就可对交换图')
    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r893:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}\setcounter{section}{18}\setcounter{subsection}{1}
\interfootnotelinepenalty=10000
\markboth{第 0 章（续）　预备知识}{以双模为核的环扩张}
\hypertarget{orig:IV.1:54}{}
""" + t.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r893:0:')+'\n'
