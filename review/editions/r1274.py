"""第三卷第一分册（0，11.6.4.2）中左导出双函子的原印记号。"""
from delta import apply


def revise(book):
    return apply(book, 'r1274')


def reader(book):
    alpha = book.index(r'\subsection{函子相对于复形 \texorpdfstring{$K_\bullet$}')
    omega = book.index(r'\subsection{函子相对于双复形 ', alpha)
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\markboth{第三卷第一分册　第零章}{函子相对于复形的超同调}
\setcounter{chapter}{0}
\setcounter{section}{11}
\setcounter{subsection}{5}
\hypertarget{orig:III.1:39}{}
""" + book[alpha:omega].strip() + '\n'
