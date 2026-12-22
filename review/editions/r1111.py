"""EGA V-H. Read two cancelled phrases from repeated letterforms, recover the incipit of the canonical section and two erased references, and delimit the integral variant of (2.1)."""
from delta import apply


def revise(book):
    return apply(book, 'r1111')


def reader(book):
    first = book.index(r'% BEGIN continuations/v18_batch088.tex')
    end = book.index(r'% END continuations/v18_batch088.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    return head + '\n' + book[first:end]
