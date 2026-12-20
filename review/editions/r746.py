"""EGA V, Montpellier 25, supplement on singular and supersingular loci."""
from delta import apply


def revise(book):
    return apply(book, 'r746')


def reader(book):
    a=book.index('% begin r746')
    b=book.index('% end r746',a)+len('% end r746')
    return (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-S}'+'\n'
            +book[a:b]+'\n')
