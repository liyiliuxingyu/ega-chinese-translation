"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1137')


def reader(book):
    a=book.index(r'\egas{22.4.7}{命题}')
    b=book.index(r'\egas{22.4.8}{注}',a)
    t=book[a:b].strip()
    t=t[:t.rfind(r'\src{')].rstrip()
    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r1137:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}\setcounter{section}{22}\setcounter{subsection}{4}
\interfootnotelinepenalty=10000
\markboth{第 0 章（续）　预备知识}{添加若干个根与嵌入维数}
\hypertarget{orig:IV.1:198}{}\subsection*{22.4　添加若干个根与嵌入维数}
""" + t.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r1137:0:')+'\n'
