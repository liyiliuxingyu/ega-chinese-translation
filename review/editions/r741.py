"""EGA V, preparatory manuscript and English witnesses."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r741')


def reader(book):
    import r639
    return r639.reader(book)
