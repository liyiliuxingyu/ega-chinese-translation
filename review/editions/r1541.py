"""第四章第四分册。广中判据的归纳与子模的交。"""
from delta import apply


def revise(book):
    return apply(book, 'r1541')


def reader(book):
    p = book.index('% IV.4，原印212至219', book.index('% BEGIN section16-body.tex'))
    a = book.index(r'\hypertarget{orig:IV4:215}{}', p)
    b = book.index(r'\hypertarget{orig:IV4:216}{}', a)
    j = book.index(r'\tag{19.7.1.6}', p)
    before = book[book.rindex(r'\begin{equation}',p,j):book.index(r'\end{equation}',j)+len(r'\end{equation}')]
    head = r"""\raggedbottom\let\cleardoublepage\clearpage
\markboth{第四章第四分册}{广中判据的三层归纳与子模的交}
\setcounter{chapter}{4}
\setcounter{section}{19}
\setcounter{subsection}{6}
\section*{广中判据的三层归纳与子模的交}
\src{214--215}
\renewcommand{\newscope}{IV-19}
"""
    defs=book[p:book.index(r'\Needspace{7\baselineskip}',p)]
    return head + defs + before + '\n' + book[a:b].rstrip() + '\n' + r'\par\endgroup' + '\n'
