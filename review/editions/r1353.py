"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1353')


def reader(book):
    a=book.index(r'\section*{记号索引}\hypertarget{orig:IV.1:252}')
    b=book.index(r'\section*{术语索引}\hypertarget{orig:IV.1:254}',a)
    t=book[a:b].strip()

    return r"""\raggedbottom\let\cleardoublepage\clearpage
\markboth{第四章第一分册　原书附录}{记号索引}
""" + t+"\n"
