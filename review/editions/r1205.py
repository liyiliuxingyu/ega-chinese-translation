"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1205')


def reader(book):
    a=book.index(r'\egas{23.1.7}{命题}')
    b=book.index(r'\subsection{诺特局部整环的整闭包}',a)
    t=book[a:b].strip()
    t=t[:t.index('% END')].strip() if '% END' in t else t
    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r1205:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}\setcounter{section}{23}\setcounter{subsection}{1}
\interfootnotelinepenalty=10000
\markboth{第 0 章（续）　预备知识}{域扩张、约化性与完备化}
\hypertarget{orig:IV.1:216}{}\subsection*{23.1　域扩张、约化性与完备化}
""" + t.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r1205:0:')+'\n'
