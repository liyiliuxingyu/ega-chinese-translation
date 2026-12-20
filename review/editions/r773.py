"""EGA V, preparatory manuscript and English witnesses."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r773')


def reader(book):
    import r671
    return r671.reader(book)
