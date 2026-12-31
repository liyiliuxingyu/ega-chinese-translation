"""第四章第四分册。广中判据中两种幂的交。"""
from delta import apply


def revise(book):
    return apply(book, 'r1545')


def reader(book):
    p = book.index('% IV.4，原印212至219', book.index('% BEGIN section16-body.tex'))
    a = book.index(r'\egap{19.7.1.8}', p)
    b = book.index(r'\egap{19.7.1.18}', a)
    head = r"""\raggedbottom\let\cleardoublepage\clearpage
\markboth{第四章第四分册}{广中判据中两种幂的交}
\setcounter{chapter}{4}
\setcounter{section}{19}
\setcounter{subsection}{6}
\section*{广中判据中两种幂的交}
\src{215--217}
\renewcommand{\newscope}{IV-19}
"""
    defs=book[p:book.index(r'\Needspace{7\baselineskip}',p)]
    return head + defs + book[a:b].rstrip() + '\n' + r'\par\endgroup' + '\n'
