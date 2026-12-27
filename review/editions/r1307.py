"""EGA V-H. Confirm the right-margin dual homomorphism and the inequality in 5.3 from the IHES typescript. Test both claims of 5.4 in the absence of finite presentation."""
from delta import apply


def revise(book):
    return apply(book, 'r1307')


def reader(book):
    first = book.index(r'% BEGIN continuations/v18_batch094.tex')
    end = book.index(r'% END continuations/v18_batch094.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    return head + '\n' + book[first:end]
