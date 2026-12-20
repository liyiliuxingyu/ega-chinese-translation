"""EGA V, preparatory manuscript and English witnesses."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r789')


def reader(book):
    import r687
    return r687.reader(book)
