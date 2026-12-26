"""EGA V-H. Compare the stages of the handwritten claims on radiciality, ramification and birationality. Check all three squares. Test monomorphisms on a first order neighbourhood."""
from delta import apply


def revise(book):
    return apply(book, 'r1247')


def reader(book):
    first = book.index(r'% BEGIN continuations/v22_section14_differential.tex')
    end = book.index(r'% END continuations/v22_section14_differential.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    return head + '\n' + book[first:end]
