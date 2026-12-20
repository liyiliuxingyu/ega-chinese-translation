"""EGA V, preparatory manuscript and English witnesses."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r725')


def reader(book):
    import r623
    return r623.reader(book)
