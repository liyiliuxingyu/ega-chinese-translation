"""第四章第四分册。横截正则性与射影极限。"""
from delta import apply


def revise(book):
    return apply(book, 'r1569')


def reader(book):
    p = book.index('% EGA IV.4，物理218–224', book.index('% BEGIN section16-body.tex'))
    a = book.index(r'\egas{19.8.2}{命题}', p)
    b = book.index(r'\Needspace{8\baselineskip}', a)
    head = r"""\raggedbottom\let\cleardoublepage\clearpage
\markboth{第四章第四分册}{横截正则性与射影极限}
\setcounter{chapter}{4}
\setcounter{section}{19}
\setcounter{subsection}{7}
\section*{横截正则性与射影极限}
\src{220--221}
\renewcommand{\newscope}{IV-19}
"""
    defs=''
    return head + defs + book[a:b].rstrip() + '\n' + r'\par' + '\n'
