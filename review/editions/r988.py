"""第四章第三分册拟截面的选取、原页回引与全册核验表。"""
from delta import apply


def revise(book):
    return apply(book, 'r988')


def reader(book):
    a = book.index(r'\subsection{普遍开态射与拟截面}')
    b = book.index(r'\section{普遍开态射的纤维研究}', a)
    return r'''\let\cleardoublepage\clearpage
\renewcommand{\newscope}{IV-13-15}
\setcounter{chapter}{4}
\setcounter{section}{14}
\setcounter{subsection}{4}
\markboth{第四章第三分册}{普遍开态射与拟截面}
\hypertarget{orig:IV.3:216}{}
''' + book[a:b]
