"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1349')


def reader(book):
    a=book.index(r'\head{第四卷第一分册参考文献（续）}')
    b=book.index('% END backmatter/v28_bibliography_IV_1.tex',a)
    c=book.index(r'\egas{23.2.8}{注}')
    d=book.index(r'\egas{23.2.9}',c)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{0-IV}
\markboth{第四章第一分册　参考文献（续）}{整闭包与参考文献}
\hypertarget{orig:IV.1:220}{}
\subsection*{第 0 章　整闭包与 Krull 环}
""" + book[c:d].replace(r'\egas{23.2.8}{注}',r'\hypertarget{r1349:0:23.2.8}{}\egas{23.2.8}{注}')+r'\clearpage'+book[a:b].replace(r'\head{第四卷第一分册参考文献（续）}',r'\section*{第四章第一分册　参考文献（续）}').replace('new:0-IV:23.2.8','r1349:0:23.2.8')+'\n'
