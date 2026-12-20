"""EGA V, preparatory manuscript and English witnesses."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r765')


def reader(book):
    import r663
    return r663.reader(book)
