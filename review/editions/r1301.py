"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1301')


def reader(book):
    a=book.index(r'\egas{1.8.5}{推论}')
    b=book.index(r'\egas{1.8.6}{推论}',a)
    t=book[a:b].strip()
    t=t[:t.rfind(r'\src{')].rstrip()
    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r1301:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-1}
\setcounter{chapter}{4}\setcounter{section}{1}\setcounter{subsection}{8}
\interfootnotelinepenalty=10000
\markboth{第四章　概形与概形态射的局部研究}{延拓到代数闭域的条件}
\hypertarget{orig:IV.1:239}{}\subsection*{1.8　延拓到代数闭域的条件}
""" + t.replace(r'\hyperlink{new:IV-1:',r'\hyperlink{r1301:0:')+'\n'
