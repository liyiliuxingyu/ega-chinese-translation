"""第四章第四分册。闭集之外的截面与延拓。"""
from delta import apply


def revise(book):
    return apply(book, 'r1585')


def reader(book):
    p = book.index('% EGA IV.4，物理218–224', book.index('% BEGIN section16-body.tex'))
    a = book.index(r'\egas{19.9.8}{命题}', p)
    b = book.index(r'\egas{19.9.9}{评注}', a)
    head = r"""\raggedbottom\let\cleardoublepage\clearpage
\markboth{第四章第四分册}{闭集之外的截面与延拓}
\setcounter{chapter}{4}
\setcounter{section}{19}
\setcounter{subsection}{8}
\section*{闭集之外的截面与延拓}
\src{224–225}
\renewcommand{\newscope}{IV-19}
"""
    defs=''
    return head + defs + book[a:b].rstrip() + '\n' + r'\par' + '\n'
