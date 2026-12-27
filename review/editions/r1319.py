"""EGA V-H. Distinguish the citations before and after renumbering in 7.1, recover both deleted remarks from three French witnesses, and bound the number of rational regular parameters over a finite extension."""
from delta import apply


def revise(book):
    return apply(book, 'r1319')


def reader(book):
    first = book.index(r'% BEGIN continuations/v18_batch097.tex')
    end = book.index(r'% END continuations/v18_batch097.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    return head + '\n' + book[first:end]
