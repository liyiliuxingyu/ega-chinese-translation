"""EGA V, preparatory manuscript and English witnesses."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r749')


def reader(book):
    import r647
    return r647.reader(book)
