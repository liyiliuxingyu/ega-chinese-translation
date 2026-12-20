"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r861')


def reader(book):
    a=book.index(r'\subsection[诺特半局部环的维数]')
    b=book.index(r'% END continuations/iv0_16_12.tex',a)
    t=book[a:b].strip()

    t=t.replace(r'\par\noindent\textbf{译者补例（齐次元的次数）',r'\clearpage\noindent\textbf{译者补例（齐次元的次数）')
    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r861:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}\setcounter{section}{16}\setcounter{subsection}{1}
\interfootnotelinepenalty=10000
\markboth{第 0 章（续）　预备知识}{诺特半局部环的维数}
\hypertarget{orig:IV.1:25}{}
""" + t.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r861:0:')+'\n'
