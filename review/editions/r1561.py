"""第四章第四分册。两层闭子预概形的法向平坦性。"""
from delta import apply


def revise(book):
    return apply(book, 'r1561')


def reader(book):
    p = book.index('% IV.4，原印212至219', book.index('% BEGIN section16-body.tex'))
    a = book.index(r'\egas{19.7.5}{推论}', p)
    b = book.index(r'\endgroup', a)
    head = r"""\raggedbottom\let\cleardoublepage\clearpage
\markboth{第四章第四分册}{两层闭子预概形的法向平坦性}
\setcounter{chapter}{4}
\setcounter{section}{19}
\setcounter{subsection}{6}
\section*{两层闭子预概形的法向平坦性}
\src{219}
\renewcommand{\newscope}{IV-19}
"""
    defs=book[p:book.index(r'\Needspace{7\baselineskip}',p)]
    return head + defs + book[a:b].rstrip() + '\n' + r'\par\endgroup' + '\n'
