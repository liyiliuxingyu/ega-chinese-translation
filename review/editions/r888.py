"""Chapter II, 8.10.7, a nonsplit example with a split third tensor power."""
from delta import apply


def revise(book):
    return apply(book, 'r888')


def reader(book):
    a = book.index('% begin r888')
    body = book[a:book.index('% end r888', a)].strip()
    return r"""\let\cleardoublepage\clearpage
\renewcommand{\newscope}{II-8}
\setcounter{chapter}{2}
\setcounter{section}{8}
\setcounter{subsection}{10}
\renewcommand{\B}{\mathscr B}
\markboth{第二章}{特征三下余法层的分裂问题}
""" + body + '\n'
