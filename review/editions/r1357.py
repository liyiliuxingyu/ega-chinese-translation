"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1357')


def reader(book):
    a=book.index(r'\section*{术语索引}\hypertarget{orig:IV.1:254}')
    b=book.index(r'% END backmatter/v28_iv1_index.tex',a)
    t=book[a:b].strip()

    t=t.replace(r'\par\noindent\textbf{译者校记。}',r'\clearpage\noindent\textbf{译者校记。}')
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\markboth{第四章第一分册　原书附录}{术语索引}
""" + t+"\n"
