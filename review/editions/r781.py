"""EGA V, preparatory manuscript and English witnesses."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r781')


def reader(book):
    import r679
    return r679.reader(book)
