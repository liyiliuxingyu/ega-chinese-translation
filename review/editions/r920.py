"""第三卷两分册题名异文、空白面和原目录定位。"""
from delta import apply


def revise(book):
    return apply(book, 'r920')


def reader(book):
    def lines(head, end=None):
        i = book.index(head)
        return book[i:book.index(end or '\n', i+len(head))] + '\n'
    intro = lines(r'\NewNote{第 8 至 13 节原载第三卷第一分册')
    blank1 = lines(r'\noindent\hypertarget{orig:III.1:80}')
    synopsis = lines(r'\begin{center}\textbf{内容提要}\end{center}' + '\n' + r'\begin{enumerate}[label=\S\,\arabic*.,leftmargin=2.8em]', '\n\n本章给出凝聚代数层上同调')
    blank2 = lines(r'\noindent\hypertarget{orig:III.1:160}')
    second = lines(r'\hypertarget{orig:III.2:5}', r'\subsection{引言}')
    seventh = lines(r'\section{模的协变同调函子中的基变换研究}')
    notation = lines(r'\noindent\textbf{译者说明。} 底本文件第 157 页为')
    biblio = lines(r'\noindent\textbf{译者说明。} 文件第 159 页', '\n\n')
    first_toc = lines(r'参考文献（续） & \hyperlink{orig:III.1:161}', '术语索引 & ')
    second_toc = lines(r'\begin{longtable}{@{}p{.86\linewidth}r@{}}' + '\n' + r'\toprule 内容 & 原页\\\midrule\endhead' + '\n' + '第 III 章', '% end r226')
    return r"""\let\cleardoublepage\clearpage
\setcounter{chapter}{3}
\markboth{第三卷}{分册题名及页序校记}
\noindent\textbf{第一分册第 0 章卷首和卷末校记节录}\par
""" + intro + r"""
\begin{flushright}（待续。）\end{flushright}\par
""" + blank1 + r"""
\par\bigskip\noindent\hypertarget{orig:III.1:81}{}\textbf{第 III 章　凝聚层的上同调研究}\par
""" + synopsis + r"""
\clearpage\noindent\textbf{第一分册第 5 节末节录}\par
\begin{flushright}（待续。）\end{flushright}\par
""" + blank2 + second + seventh + r"""
\clearpage\markboth{第三卷}{分册题名及页序校记}
\noindent\textbf{第一分册附录节录}\par
\par\medskip\noindent\hypertarget{orig:III.1:162}{}\textbf{记号索引}\par
""" + notation + r"""
\par\medskip\noindent\hypertarget{orig:III.1:161}{}\textbf{参考文献（续）}\par
""" + biblio + r"""
\noindent\textbf{第一分册原目录第 167 页节录}
\begin{longtable}{@{}p{.78\linewidth}r@{}}
""" + first_toc + r"""
\end{longtable}
\clearpage
\noindent\hypertarget{orig:III.2:83}{}\textbf{第二分册原著目录}\par
""" + second_toc
