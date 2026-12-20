"""EGA V, Montpellier 25, supplement on singular and supersingular loci."""
from delta import apply


def revise(book):
    return apply(book, 'r742')


def reader(book):
    a=book.index('% begin r742')
    b=book.index('% end r742',a)+len('% end r742')
    return (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-S}'+'\n'
            +book[a:b]+'\n')
