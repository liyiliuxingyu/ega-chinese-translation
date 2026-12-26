"""EGA V-H. Recover the earlier homotopy index, distinguish the two clauses originally labelled c), and collate the two versions of the finite-set paragraph."""
from delta import apply


def revise(book):
    return apply(book, 'r1235')


def reader(book):
    first = book.index(r'% BEGIN continuations/v21_section13_remarks.tex')
    end = book.index(r'% END continuations/v21_section13_remarks.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    return head + '\n' + book[first:end]
