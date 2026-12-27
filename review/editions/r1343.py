"""EGA V-H. Read the two complementary right margins of the codepth condition in 8.5, and the wording before revision in 8.6. Contrast both Serre conditions in every positive degree on the same presentation."""
from delta import apply


def revise(book):
    return apply(book, 'r1343')


def reader(book):
    first = book.index(r'% BEGIN continuations/v18_batch103.tex')
    end = book.index(r'% END continuations/v18_batch103.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    return head + '\n' + book[first:end]
