"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1309')


def reader(book):
    a=book.index(r'\hypertarget{orig:IV.1:241}{}\egas{1.8.7}{命题}')
    b=book.index(r'\subsection{pro-可构造集与 ind-可构造集}',a)
    t=book[a:b].strip()
    t=t[:t.index('% END continuations/')].rstrip()
    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r1309:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-1}
\setcounter{chapter}{4}\setcounter{section}{1}\setcounter{subsection}{8}
\interfootnotelinepenalty=10000
\markboth{第四章　概形与概形态射的局部研究}{纤维态射的满射性与根式性}
\subsection*{1.8　纤维态射的满射性与根式性}
""" + t.replace(r'\hyperlink{new:IV-1:',r'\hyperlink{r1309:0:')+'\n'
