"""EGA V, preparatory manuscript and English witnesses."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r757')


def reader(book):
    import r655
    return r655.reader(book).replace(r'\par\medskip\noindent\textbf{译者补证。用像维数', r'\clearpage\noindent\textbf{译者补证。用像维数', 1)
