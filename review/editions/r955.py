"""EGA V-H. The boxed inclusion problem and the marginal insert on Serre conditions."""
from delta import apply


def revise(book):
    return apply(book, 'r955')


def reader(book):
    first = book.index(r'% BEGIN continuations/v18_batch100.tex')
    end = book.index(r'% END continuations/v18_batch101.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    return head + '\n' + book[first:end]
