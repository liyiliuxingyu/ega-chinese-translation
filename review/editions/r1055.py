"""EGA V-H. Last typed English leaf, the variable-rank functor and the scheme structure of inclusion among projective subbundles."""
from delta import apply


def revise(book):
    return apply(book, 'r1055')


def reader(book):
    first = book.index(r'% BEGIN continuations/v19_section11.tex')
    end = book.index(r'% END continuations/v19_section11.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    return head + '\n' + book[first:end]
