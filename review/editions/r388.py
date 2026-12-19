"""Chapter II, first errata list from I 1.8.7 to the end."""
from delta import apply


def revise(book):
    return apply(book, 'r388')


def reader(book):
    source = book.index('% BEGIN backmatter/volume_II.tex')
    start = book.index(r'\erritem{1.8.7}{推论}', source)
    stop = book.index('% END backmatter/volume_II.tex', start)
    return r"""\setcounter{chapter}{2}
\unnumberedchapter{勘误与增补（清单一，续）}
\src{220--222，自增补（1.8.7）}
""" + book[start:stop]
