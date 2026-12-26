"""EGA V-H. Separate typed and manuscript indices in the regularity criterion in 5.2-5.7. Show that Serre condition S_(m-1) does not suffice even for coordinate sections."""
from delta import apply


def revise(book):
    return apply(book, 'r1199')


def reader(book):
    first = book.index('% VH12:5')
    end = book.index(r'% END continuations/v20_section12_extensions.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    return head + '\n' + book[first:end]
