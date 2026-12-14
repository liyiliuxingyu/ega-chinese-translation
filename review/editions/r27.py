"""Volume I, notation and term indexes, original contents and imprint."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r27')


def reader(book):
    start = book.index('% BEGIN notation_index.tex')
    stop = book.index(r'\noindent\textbf{原扉页与版权页的出版信息。}', start)
    body = book[start:stop]
    # Some inherited linked headings contain TeX commands with nested braces.
    # Their destinations lie outside this extract.
    body = re.sub(r'^\\hyperlink\{heading:[^{}]+\}\{(.+)\}(&\d+\\\\)$',
                  r'\1\2', body, flags=re.M)
    return r"""\let\cleardoublepage\clearpage
\backmatter
""" + body.rstrip().removesuffix(r'\bigskip').rstrip() + '\n'
