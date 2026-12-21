"""EGA V-H. Pairing formula in French and typescript, the sixteen incidence arrows and inclusion of scheme-theoretic sections."""
from delta import apply


def revise(book):
    return apply(book, 'r979')


def reader(book):
    first = book.index(r'% BEGIN continuations/v18_batch088.tex')
    end = book.index(r'% END continuations/v18_batch088.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    return head + '\n' + book[first:end]
