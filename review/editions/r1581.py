"""第四章第四分册。纤维深度的开性与逆紧性。"""
from delta import apply


def revise(book):
    return apply(book, 'r1581')


def reader(book):
    p = book.index('% EGA IV.4，物理218–224', book.index('% BEGIN section16-body.tex'))
    a = book.index(r'\egas{19.9.6}{命题}', p)
    b = book.index(r'\egas{19.9.8}{命题}', a)
    head = r"""\raggedbottom\let\cleardoublepage\clearpage
\markboth{第四章第四分册}{纤维深度的开性与逆紧性}
\setcounter{chapter}{4}
\setcounter{section}{19}
\setcounter{subsection}{8}
\section*{纤维深度的开性与逆紧性}
\src{223–224}
\renewcommand{\newscope}{IV-19}
"""
    defs=''
    return head + defs + book[a:b].rstrip() + '\n' + r'\par' + '\n'
