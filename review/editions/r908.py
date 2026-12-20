"""第一卷原印第 104 至 155 页与第 3 至 7 节目录定位。"""
from delta import apply


def revise(book):
    return apply(book, 'r908')


def reader(book):
    a = book.index('% EGA I | 原印 104 | 文件页 103')
    body = book[a:book.index(r'\srcpage{156}', a)]
    c = book.index(r'\hyperlink{heading:1:3}{\textbf{§3\quad 预概形的积}}&')
    d = book.index('\n', book.index(r'\hyperlink{heading:1:7.1}{7.1\quad', c))
    toc = '\n'.join(line for line in book[c:d].splitlines() if '&' in line)
    # Keep the same legal math line breaks as in the bound edition.
    body = body.replace(r"$(X_{(S')})_{(S'')}=X_{(S'')}$", r"$(X_{(S')})_{(S'')}\allowbreak =X_{(S'')}$")
    body = body.replace(r'$X(Z)_T,Y(Z)_T,S(Z)_T$', r'$X(Z)_T,\allowbreak Y(Z)_T,\allowbreak S(Z)_T$')
    body = body.replace(r'也交换。由 $g_1=g_2$，',r'\begingroup\rightskip=0pt plus 1.6em\relax 也交换。由 $g_1=g_2$，')
    body = body.replace(r'因此结论由（\hyperlink{para:1:5.3.15}{5.3.15}）得到。',r'因此结论由（\hyperlink{para:1:5.3.15}{5.3.15}）得到。\par\endgroup')
    refs = []
    for i in (1, 11, 13, 21):
        head = r'\bibitem[' + str(i) + ']{b' + str(i) + '}'
        k = book.index(head, book.index('% BEGIN bibliography.tex'))
        z = book.index(r'\end{thebibliography}', k)
        next_item = book.find(r'\bibitem', k+1, z)
        if next_item >= 0:
            z = next_item
        refs.append(book[k:z].strip())
    return r"""\let\cleardoublepage\clearpage
\setcounter{chapter}{1}
\setcounter{section}{2}
\setcounter{subsection}{5}
\markboth{第一章}{预概形的积、浸入与有限性}
""" + body + r"""
\clearpage
\noindent\textbf{原目录第 226 至 227 页节录}\par
\begin{longtable}{@{}p{.81\linewidth}r@{}}
""" + toc + r"""
\end{longtable}
\renewcommand{\bibname}{原著参考文献节录}
\begin{thebibliography}{99}
""" + '\n'.join(refs) + r"""
\end{thebibliography}
"""
