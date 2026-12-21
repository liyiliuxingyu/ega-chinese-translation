"""第三卷两分册原页入口与第二分册第 7.7 小节的跨页范围。"""
from delta import apply


def revise(book):
    return apply(book, 'r932')


def reader(book):
    i = book.index(r'\subsection{对固有态射的应用　I．交换性质}\hypertarget{heading:3:7.7}')
    j = book.index(r'\subsection{对固有态射的应用　II．上同调平坦性判据}', i)
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\setcounter{chapter}{3}
\setcounter{section}{7}
\setcounter{subsection}{6}
\renewcommand{\newscope}{III-2}
\markboth{第 III 章　凝聚层的上同调研究（续）}{对固有态射的应用}
\noindent\hypertarget{orig:III.2:65}{}\textbf{第二分册第 65 页节录，自第 7.7 小节起}\par
""" + book[i:j].strip() + '\n'
