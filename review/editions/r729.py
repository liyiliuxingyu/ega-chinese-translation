"""EGA V, preparatory manuscript and English witnesses."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r729')


def reader(book):
    import r627
    return r627.reader(book)
