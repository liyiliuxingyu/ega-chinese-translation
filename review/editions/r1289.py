"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1289')


def reader(book):
    a=book.index(r'\egap{1.7.20}')
    b=book.index(r'\subsection{有限表示态射与可构造集}\hypertarget{heading:IV:1.8}',a)
    t=book[a:b].strip()

    t=t.replace('这个用交集给出的界可以达到。',r'\clearpage 这个用交集给出的界可以达到。')
    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r1289:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-1}
\setcounter{chapter}{4}\setcounter{section}{1}\setcounter{subsection}{7}
\interfootnotelinepenalty=10000
\markboth{第四章　概形与概形态射的局部研究}{高次直像消没的上界}
\hypertarget{orig:IV.1:237}{}\subsection*{1.7　高次直像消没的上界}
""" + t.replace(r'\hyperlink{new:IV-1:',r'\hyperlink{r1289:0:')+'\n'
