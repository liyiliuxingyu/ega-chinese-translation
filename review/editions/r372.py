"""Chapter II, bibliography and notation index, witness leaves 201 through 205."""
from delta import apply


def revise(book):
    return apply(book, 'r372')


def reader(book):
    source = book.index('% BEGIN backmatter/volume_II.tex')
    start = book.index(r'\unnumberedchapter{第二卷参考文献（续）}', source)
    stop = book.index(r'\unnumberedchapter{第二卷原著术语索引}', start + 1)
    return r'\setcounter{chapter}{2}' + '\n' + book[start:stop]
