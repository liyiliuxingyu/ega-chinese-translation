"""Chapter II, 8.10.7, a sufficient condition using a positive tensor power."""
from delta import apply


def revise(book):
    return apply(book, 'r884')


def reader(book):
    a = book.index('% begin r884')
    body = book[a:book.index('% end r884', a)].strip()
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{II-8}
\setcounter{chapter}{2}
\setcounter{section}{8}
\setcounter{subsection}{10}
\renewcommand{\B}{\mathscr B}
\markboth{第二章}{Grauert 判别准则与正次幂的分裂}
""" + body + '\n'
