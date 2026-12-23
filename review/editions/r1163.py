"""EGA V-H. Check the cancelled quotients and the generic-fibre conditions, record the parallel usage of cunutesque and classify linear hyperplanes in the exceptional closure."""
from delta import apply


def revise(book):
    return apply(book, 'r1163')


def reader(book):
    first = book.index(r'% BEGIN continuations/v19_8_end.tex')
    end = book.index(r'% END continuations/v19_8_end.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    return head + '\n' + book[first:end]
