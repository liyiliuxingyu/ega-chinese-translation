"""第四章第四分册。第 20 节导言　亚纯函数与伪态射。"""
from delta import apply


def revise(book):
    return apply(book, 'r1593')


def reader(book):
    p = book.index('% BEGIN section20-body.tex', book.index('% BEGIN section16-body.tex'))
    a = book.index(r'第 20、21 节的大部分概念与结果', p)
    b = book.index(r'\Needspace{8\baselineskip}', a)
    head = r"""\raggedbottom\let\cleardoublepage\clearpage
\markboth{第四章第四分册}{第 20 节导言　亚纯函数与伪态射}
\setcounter{chapter}{4}
\setcounter{section}{20}
\setcounter{subsection}{0}
\section*{第 20 节导言　亚纯函数与伪态射}
\src{225--226}
\renewcommand{\newscope}{IV-20}
"""
    defs=''
    return head + defs + book[a:b].rstrip() + '\n' + r'\par' + '\n'
