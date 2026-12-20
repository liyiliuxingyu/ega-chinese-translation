"""EGA V, preparatory manuscript and English witnesses."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r785')


def reader(book):
    import r683
    return r683.reader(book)
