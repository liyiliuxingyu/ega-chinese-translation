"""EGA V, preparatory manuscript and English witnesses."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r769')


def reader(book):
    import r667
    return r667.reader(book)
