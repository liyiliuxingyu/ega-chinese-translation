"""EGA V, preparatory manuscript and English witnesses."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r745')


def reader(book):
    import r643
    return r643.reader(book).replace(r'\egasection{§5', r'\clearpage\egasection{§5', 1)
