"""EGA V-H. Restore the superseded wording on the pencil, check the order of a local basis and prove a converse to the blow-up criterion over locally noetherian schemes."""
from delta import apply


def revise(book):
    return apply(book, 'r1171')


def reader(book):
    first = book.index(r'% BEGIN continuations/v19_section10.tex')
    end = book.index(r'% END continuations/v19_section10.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    return head + '\n' + book[first:end]
