"""Chapter II, terminology index, witness leaves 206 through 209."""
from delta import apply


def revise(book):
    return apply(book, 'r376')


def reader(book):
    source = book.index('% BEGIN backmatter/volume_II.tex')
    start = book.index(r'\unnumberedchapter{第二卷原著术语索引}', source)
    stop = book.index(r'\unnumberedchapter{第二卷原著目录}', start + 1)
    return r'\setcounter{chapter}{2}' + '\n' + book[start:stop]
