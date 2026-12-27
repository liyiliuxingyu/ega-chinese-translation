"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1317')


def reader(book):
    a=book.index(r'\egas{1.9.3}{命题}')
    b=book.index(r'\egas{1.9.4}{定义}',a)
    t=book[a:b].strip()
    t=t[:t.rfind(r'\src{')].rstrip()
    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r1317:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-1}
\setcounter{chapter}{4}\setcounter{section}{1}\setcounter{subsection}{9}
\interfootnotelinepenalty=10000
\markboth{第四章　概形与概形态射的局部研究}{拟紧单态射的像}
\hypertarget{orig:IV.1:242}{}\subsection*{1.9　拟紧单态射的像}
""" + t.replace(r'\hyperlink{new:IV-1:',r'\hyperlink{r1317:0:')+'\n'
