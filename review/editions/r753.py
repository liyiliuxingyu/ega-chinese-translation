"""EGA V, preparatory manuscript and English witnesses."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r753')


def reader(book):
    import r651
    return r651.reader(book).replace(r'\subsection*{译者查考', r'\clearpage\subsection*{译者查考', 1)
