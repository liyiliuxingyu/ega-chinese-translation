"""Chapter II, first errata list through the corollary I 1.8.6."""
from delta import apply


def revise(book):
    return apply(book, 'r384')


def reader(book):
    source = book.index('% BEGIN backmatter/volume_II.tex')
    start = book.index(r'\unnumberedchapter{勘误与增补（清单一）}', source)
    stop = book.index(r'\erritem{1.8.7}{推论}', start + 1)
    body = book[start:stop].replace(r'\src{217--222}', r'\src{217--220，至增补（1.8.6）}', 1)
    return r'\setcounter{chapter}{2}' + '\n' + body
