"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1361')


def reader(book):
    a=book.index(r'\head{第四卷第一分册原目录}')
    b=book.index(r'% END backmatter/v28_iv1_toc.tex',a)
    t=book[a:b].strip()
    t=t.replace(r'\head{第四卷第一分册原目录}',r'\section*{第四章第一分册　原目录}')
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\markboth{第四章第一分册　原书附录}{原目录}
""" + t+"\n"
