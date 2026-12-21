"""第三卷第一分册存在性定理中的零化指数和闭浸入。"""
from delta import apply


def revise(book):
    return apply(book, 'r952')


def reader(book):
    def span(begin, end):
        i = book.index(begin, book.index('% BEGIN text/ch3_01_05.tex'))
        return book[i:book.index(end, i+len(begin))].strip()+'\n'

    a = span(r'\egastatement{5.2.4}{推论}', r'\egapar{5.2.5}')
    b = span(r'\egastatement{5.3.4}{引理}', r'\egapar{5.3.5}')
    c = span(r'\egapar{5.3.5}', r'\Needspace{9\baselineskip}')
    c = c.replace('现在可对', r'\Needspace{5\baselineskip}'+'\n现在可对')
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\setcounter{chapter}{3}
\markboth{第 III 章　凝聚层的上同调研究}{存在性定理　整体生成与理想幂零化}
\noindent\textbf{第三卷第一分册第 5 节节录}\par
\src{\hyperlink{orig:III.1:152}{152}、\hyperlink{orig:III.1:153}{153}、\hyperlink{orig:III.1:154}{154}、\hyperlink{orig:III.1:155}{155}、\hyperlink{orig:III.1:156}{156}}
\hypertarget{orig:III.1:152}{}
""" + a + r"""
\par\medskip
\noindent\hypertarget{orig:III.1:154}{}\textbf{第 5.3 小节末两条}\par
""" + b + '\n' + c
