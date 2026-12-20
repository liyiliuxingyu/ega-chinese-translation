"""EGA V, preparatory manuscript and English witnesses."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r777')


def reader(book):
    import r675
    return r675.reader(book)
