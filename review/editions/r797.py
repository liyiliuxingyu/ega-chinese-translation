"""EGA V, preparatory manuscript and English witnesses."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r797')


def reader(book):
    import r691
    return r691.reader(book)
