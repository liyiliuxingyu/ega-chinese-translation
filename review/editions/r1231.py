"""EGA V-H. Recover the superscript 3 in the quadric example. Compare the earlier dimension formula and verify the condition on the centre by polarity, including characteristic two."""
from delta import apply


def revise(book):
    return apply(book, 'r1231')


def reader(book):
    first = book.index(r'% BEGIN continuations/v21_section13_bertini.tex')
    end = book.index(r'% END continuations/v21_section13_bertini.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    return head + '\n' + book[first:end]
