"""EGA V-H. The two unlabelled squares, surviving strokes in the deleted dimension axiom and a proof using the image of bad pairs."""
from delta import apply


def revise(book):
    return apply(book, 'r975')


def reader(book):
    first = book.index(r'% BEGIN continuations/v23_section15_setup.tex')
    end = book.index(r'% END continuations/v23_section15_smoothness.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    return head + '\n' + book[first:end]
