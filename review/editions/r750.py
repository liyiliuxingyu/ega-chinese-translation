"""EGA V, Montpellier 25, supplement on singular and supersingular loci."""
from delta import apply


def revise(book):
    return apply(book, 'r750')


def reader(book):
    a=book.index('% begin r750')
    b=book.index('% end r750',a)+len('% end r750')
    return (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-S}'+'\n'
            +book[a:b]+'\n')
