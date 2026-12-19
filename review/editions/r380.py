"""Chapter II, table of contents, witness leaves 210 through 213."""
from delta import apply


def revise(book):
    return apply(book, 'r380')


def reader(book):
    source = book.index('% BEGIN backmatter/volume_II.tex')
    start = book.index(r'\unnumberedchapter{第二卷原著目录}', source)
    stop = book.index(r'\unnumberedchapter{勘误与增补（清单一）}', start + 1)
    return r'\setcounter{chapter}{2}' + '\n' + book[start:stop]
