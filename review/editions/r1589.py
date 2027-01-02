"""第四章第四分册。沿闭集的深度与限制同态。"""
from delta import apply


def revise(book):
    return apply(book, 'r1589')


def reader(book):
    p = book.index('% EGA IV.4，物理218–224', book.index('% BEGIN section16-body.tex'))
    a = book.index(r'\egas{19.9.9}{评注}', p)
    b = book.index(r'% END section19-body.tex', a)
    head = r"""\raggedbottom\let\cleardoublepage\clearpage
\markboth{第四章第四分册}{沿闭集的深度与限制同态}
\setcounter{chapter}{4}
\setcounter{section}{19}
\setcounter{subsection}{8}
\section*{沿闭集的深度与限制同态}
\src{225}
\renewcommand{\newscope}{IV-19}
"""
    defs=''
    return head + defs + book[a:b].rstrip() + '\n' + r'\par' + '\n'
