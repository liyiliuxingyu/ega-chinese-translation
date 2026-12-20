"""EGA V, preparatory manuscript and English witnesses."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r733')


def reader(book):
    import r631
    return r631.reader(book)
