"""第四章第四分册。射影极限上的正则性。"""
from delta import apply


def revise(book):
    return apply(book, 'r1565')


def reader(book):
    p = book.index('% EGA IV.4，物理218–224', book.index('% BEGIN section16-body.tex'))
    a = book.index(r'本小节中，关于射影极限的记号', p)
    b = book.index(r'\egas{19.8.2}{命题}', a)
    head = r"""\raggedbottom\let\cleardoublepage\clearpage
\markboth{第四章第四分册}{射影极限上的正则性}
\setcounter{chapter}{4}
\setcounter{section}{19}
\setcounter{subsection}{7}
\section*{射影极限上的正则性}
\src{219--220}
\renewcommand{\newscope}{IV-19}
"""
    defs=''
    return head + defs + book[a:b].rstrip() + '\n' + r'\par' + '\n'
