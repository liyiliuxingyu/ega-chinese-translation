"""EGA V, preparatory manuscript and English witnesses."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r761')


def reader(book):
    import r659
    return r659.reader(book).replace(r'\par\medskip\noindent\textbf{译者补充。所需', r'\clearpage\noindent\textbf{译者补充。所需', 1)
