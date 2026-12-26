"""EGA V-H. Distinguish the two states of Proposition 14.1(b), its dimension bounds and the marginal addition to 14.3. Test the missing hypothesis on a projected blown-up plane."""
from delta import apply


def revise(book):
    return apply(book, 'r1243')


def reader(book):
    first = book.index(r'% BEGIN continuations/v22_section14_fibers.tex')
    end = book.index(r'% END continuations/v22_section14_fibers.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    return head + '\n' + book[first:end]
