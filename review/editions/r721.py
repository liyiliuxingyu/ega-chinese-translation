"""EGA V, preparatory manuscript and English witnesses."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r721')


def reader(book):
    import r619
    return r619.reader(book)
