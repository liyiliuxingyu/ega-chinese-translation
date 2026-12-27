"""EGA V-H. Distinguish the two cancellations at the head of p. 24 and the missing parameter in 5.7. Characterize the validity of the 5.5 criterion for fixed and higher Veronese embeddings."""
from delta import apply


def revise(book):
    return apply(book, 'r1311')


def reader(book):
    first = book.index(r'% BEGIN continuations/v18_batch095.tex')
    end = book.index(r'% END continuations/v18_batch095.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    return head + '\n' + book[first:end]
