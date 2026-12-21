"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r965')


def reader(book):
    a=book.index(r'\subsection{相对形式光滑代数}')
    b=book.index(r'% END continuations/iv0_19_9_10.tex',a)
    t=book[a:b].strip()

    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r965:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}\setcounter{section}{19}\setcounter{subsection}{8}
\interfootnotelinepenalty=10000
\markboth{第 0 章（续）　预备知识}{相对形式光滑、形式非分歧与形式平展}
\hypertarget{orig:IV.1:114}{}
""" + t.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r965:0:')+'\n'
