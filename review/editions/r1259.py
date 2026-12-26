"""EGA V-H. Collate the sixteen headings and the note on birational maps against the two leaves at IHES. Recover the last letter of aurais and the marginal section number."""
from delta import apply


def revise(book):
    return apply(book, 'r1259')


def reader(book):
    first = book.index(r'% BEGIN continuations/v18_first_preface.tex')
    end = book.index(r'% END continuations/v18_first_preface.tex', first)
    head = (r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}'
            r'\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000')
    return head + '\n' + book[first:end]
