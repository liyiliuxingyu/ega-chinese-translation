"""第三卷秩不等式的两个检验模。"""
from delta import apply


def revise(book):
    return apply(book, 'r1020')


def reader(book):
    i = book.index('% BEGIN continuations/iii2_75_76.tex')
    a = book.index(r'\egas{7.6.9}{定理}', i)
    k = book.index('% end r1020', a)
    return r'''\let\cleardoublepage\clearpage
\raggedbottom
\setcounter{chapter}{3}
\renewcommand{\newscope}{III-2}
\markboth{第三卷}{秩不等式}
\noindent\textbf{第三卷第二分册　同调函子的秩不等式}\par
\hypertarget{orig:III.2:63}{}
\src{\hyperlink{orig:III.2:63}{63}、\hyperlink{orig:III.2:64}{64}、\hyperlink{orig:III.2:65}{65}}
''' + book[a:k]
