"""第三卷第二分册 Euler–Poincaré 特征数的求和指标与奇次秩公式。"""
from delta import apply


def revise(book):
    return apply(book, 'r936')


def reader(book):
    i = book.index(r'\egas{7.9.4}{定理}\hypertarget{cov:3:7.9.4}')
    j = book.index(r'\egas{7.9.13}{推论}', i)
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\setcounter{chapter}{3}
\renewcommand{\newscope}{III-2}
\markboth{第 III 章　凝聚层的上同调研究（续）}{Euler--Poincaré 特征数与 Hilbert 多项式}
\noindent\hypertarget{orig:III.2:76}{}\textbf{第三卷第二分册第 7.9 小节节录}\par
\src{\hyperlink{orig:III.2:76}{76}、\hyperlink{orig:III.2:77}{77}、\hyperlink{orig:III.2:78}{78}、\hyperlink{orig:III.2:79}{79}}
""" + book[i:j].strip() + '\n'
