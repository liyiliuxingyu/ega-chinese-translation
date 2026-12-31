"""第四章第四分册。广中判据的相伴素理想和常数项。"""
from delta import apply


def revise(book):
    return apply(book, 'r1537')


def reader(book):
    p = book.index('% IV.4，原印212至219', book.index('% BEGIN section16-body.tex'))
    a = book.index(r'\egap{19.7.1.2}', p)
    b = book.index(r'\hypertarget{orig:IV4:215}{}', a)
    head = r"""\raggedbottom\let\cleardoublepage\clearpage
\markboth{第四章第四分册}{广中判据的相伴素理想与常数项}
\setcounter{chapter}{4}
\setcounter{section}{19}
\setcounter{subsection}{6}
\section*{广中判据的相伴素理想与常数项}
\src{214}
\renewcommand{\newscope}{IV-19}
"""
    defs=book[p:book.index(r'\Needspace{7\baselineskip}',p)]
    return head + defs + book[a:b].rstrip() + '\n' + r'\par\endgroup' + '\n'
