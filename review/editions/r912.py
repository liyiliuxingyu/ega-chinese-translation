"""第一卷原印第 156 至 169 页及有理函数层公式两版。"""
from delta import apply


def revise(book):
    return apply(book, 'r912')


def reader(book):
    a = book.index(r'\srcpage{156}')
    body = book[a:book.index('% EGAI.pdf 169 / 原印 170。', a)]
    c = book.index(r'\hyperlink{heading:1:7.2}{7.2\quad')
    d = book.index('\n', book.index(r'\hyperlink{heading:1:9.1}{9.1\quad', c))
    toc = book[c:d]
    # The original and the author's replacement share the printed equation number.
    u = book.index(r'\hypertarget{errata:I:7.3.8}{}')
    corrected = book[book.rindex('\n', 0, u)+1:book.index(r'\par\addvspace',u)]
    refs = []
    for i in (1, 10, 11):
        head = r'\bibitem[' + str(i) + ']{b' + str(i) + '}'
        k = book.index(head, book.index('% BEGIN bibliography.tex'))
        refs.append(book[k:book.index(r'\bibitem', k+1)].strip())
    return r"""\let\cleardoublepage\clearpage
\setcounter{chapter}{1}
\setcounter{section}{7}
\setcounter{subsection}{1}
\markboth{第一章}{有理映射与 Chevalley 概形}
""" + body + r"""
\clearpage
\noindent\textbf{原目录第 227 页节录}\par
\begin{longtable}{@{}p{.81\linewidth}r@{}}
""" + toc + r"""
\end{longtable}
\par\bigskip
\noindent\textbf{作者改文。第二卷第 221 至 222 页《勘误与增补》清单一节录}\par
""" + corrected + r"""
\renewcommand{\bibname}{原著参考文献节录}
\begin{thebibliography}{99}
""" + '\n'.join(refs) + r"""
\end{thebibliography}
"""
