"""EGA V-H. Check the wording and two squares of the axiomatic setup. Compare the deleted dimension statement and prove invariance of the nonemptiness axiom under field extension."""
from delta import apply


def revise(book):
    return apply(book, 'r1251')


def reader(book):
    first = book.index(r'% BEGIN continuations/v23_section15_setup.tex')
    end = book.index(r'% END continuations/v23_section15_setup.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    return head + '\n' + book[first:end]
