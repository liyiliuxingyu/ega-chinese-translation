"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1253')


def reader(book):
    a=book.index(r'\egas{1.4.4}{命题}')
    b=book.index(r'\egas{1.4.7}{命题}',a)
    t=book[a:b].strip()

    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r1253:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-1}
\setcounter{chapter}{4}\setcounter{section}{1}\setcounter{subsection}{4}
\interfootnotelinepenalty=10000
\markboth{第四章　概形与概形态射的局部研究}{有限表示与定义理想}
\hypertarget{orig:IV.1:232}{}\subsection*{1.4　有限表示与定义理想}
""" + t.replace(r'\hyperlink{new:IV-1:',r'\hyperlink{r1253:0:')+'\n'
