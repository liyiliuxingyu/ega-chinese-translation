"""IV.3, 13.3.1, exact conditions at a point of the base."""
from delta import apply


def revise(book):
    return apply(book, 'r892')


def reader(book):
    a = book.index('% begin r892')
    body = book[a:book.index('% end r892', a)].strip()
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-13-15}
\setcounter{chapter}{4}
\setcounter{section}{13}
\setcounter{subsection}{3}
\markboth{第四章第三分册}{局部等维判据对底的要求}
""" + body + '\n'
