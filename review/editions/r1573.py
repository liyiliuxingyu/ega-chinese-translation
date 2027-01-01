"""第四章第四分册。正则序列与沿子集的深度。"""
from delta import apply


def revise(book):
    return apply(book, 'r1573')


def reader(book):
    p = book.index('% EGA IV.4，物理218–224', book.index('% BEGIN section16-body.tex'))
    a = book.index(r'\egap{19.9.1}', p)
    b = book.index(r'\egas{19.9.3}{命题}', a)
    head = r"""\raggedbottom\let\cleardoublepage\clearpage
\markboth{第四章第四分册}{正则序列与沿子集的深度}
\setcounter{chapter}{4}
\setcounter{section}{19}
\setcounter{subsection}{8}
\section*{正则序列与沿子集的深度}
\src{222}
\renewcommand{\newscope}{IV-19}
"""
    defs=''
    return head + defs + book[a:b].rstrip() + '\n' + r'\par' + '\n'
