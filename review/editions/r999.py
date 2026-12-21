"""EGA V-H. Deleted cross-references and marginal marks in 8.4–8.6. Determine the entire exceptional set for 8.5."""
from delta import apply


def revise(book):
    return apply(book, 'r999')


def reader(book):
    first = book.index(r'% BEGIN continuations/v18_batch102.tex')
    end = book.index(r'% END continuations/v18_batch103.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    return head + '\n' + book[first:end]
