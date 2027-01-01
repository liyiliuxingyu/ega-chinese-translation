"""第四章第四分册。沿闭集的深度与平坦换底。"""
from delta import apply


def revise(book):
    return apply(book, 'r1577')


def reader(book):
    p = book.index('% EGA IV.4，物理218–224', book.index('% BEGIN section16-body.tex'))
    a = book.index(r'\egas{19.9.3}{命题}', p)
    b = book.index(r'\egas{19.9.6}{命题}', a)
    head = r"""\raggedbottom\let\cleardoublepage\clearpage
\markboth{第四章第四分册}{沿闭集的深度与平坦换底}
\setcounter{chapter}{4}
\setcounter{section}{19}
\setcounter{subsection}{8}
\section*{沿闭集的深度与平坦换底}
\src{222–223}
\renewcommand{\newscope}{IV-19}
"""
    defs=''
    return head + defs + book[a:b].rstrip() + '\n' + r'\par' + '\n'
