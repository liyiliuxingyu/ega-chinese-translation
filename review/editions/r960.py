"""第三卷谱序列的退化条件与两项滤过复形。"""
from delta import apply


def revise(book):
    return apply(book, 'r960')


def reader(book):
    def span(begin, end):
        i = book.index(begin)
        return book[i:book.index(end,i+len(begin))].strip()+'\n'

    a = span(r'\egapar{11.1.6}\hypertarget{ss:0:11.1.6}',r'\egapar{11.1.7}')
    b = span(r'\hypertarget{err3b:1}{}',r'\Corr{2}{III')
    c = span(r'\egas{6.7.7}{命题}\hypertarget{hypt:3:6.7.7}', r'\egas{6.7.8}')
    i = book.index(r'\egas{6.9.6}{推论}\hypertarget{hypt:3:6.9.6}')
    j = book.index(r'\begin{proof}',i)
    d = book[j:book.index(r'\par\Needspace{13\baselineskip}',j)].strip()
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\markboth{第 0 章　同调代数补充}{谱序列的退化与滤过}
\noindent\textbf{第三卷第一分册第 26 页及译者补证}\par
""" + a + r"""
\clearpage
\noindent\textbf{第四章第四分册第 347 页　清单三 B 第 1 项}\par
""" + b + r"""
\par\medskip
\setcounter{chapter}{3}
\renewcommand{\newscope}{III-2}
\noindent\textbf{第三卷第二分册第 29 页}\par
""" + c + r"""
\clearpage
\markboth{第 III 章　凝聚层的上同调研究（续）}{两种边缘同态}
\noindent\textbf{第三卷第二分册第 37 页　（6.9.6）证明及译者补证}\par
""" + d + '\n'
