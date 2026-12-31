"""第四章第四分册。广中判据的分离假设和根条件。"""
from delta import apply


def revise(book):
    return apply(book, 'r1533')


def reader(book):
    a = book.index('% IV.4，原印212至219', book.index('% BEGIN section16-body.tex'))
    b = book.index(r'\egap{19.7.1.2}', a)
    head = r"""\raggedbottom\let\cleardoublepage\clearpage
\markboth{第四章第四分册}{广中的法向平坦判据}
\setcounter{chapter}{4}
\setcounter{section}{19}
\setcounter{subsection}{6}
\src{212--214}
\renewcommand{\newscope}{IV-19}
"""
    return head + book[a:b].rstrip() + '\n' + r'\par\endgroup' + '\n'
