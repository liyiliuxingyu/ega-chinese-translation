"""第三卷第一分册射影极限与双函子谱序列的原印记号。"""
from delta import apply


def revise(book):
    return apply(book, 'r928')


def reader(book):
    def part(start, stop):
        i = book.index(start)
        return book[i:book.index(stop, i+len(start))].strip() + '\n'
    projective = part(r'\egapar{8.1.9}\hypertarget{rep:0:8.1.9}', r'\egapar{8.1.10}')
    upper = part(r'\egapar{11.4.6}\hypertarget{ss:0:11.4.6}', r'\egastatement{11.4.7}')
    lower = part(r'\egapar{11.6.4}\hypertarget{ss:0:11.6.4}', r'\par\Needspace{20\baselineskip}')
    ext = part(r'\egastatement{12.3.4}{命题}\hypertarget{coh:0:12.3.4}', r'\begin{proof}')
    k = book.index(r'\hypertarget{errIIIA:0:12.3.4}{}')
    erratum = book[k:book.index('\n', k)-1]
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\setcounter{chapter}{0}
\markboth{第 0 章　预备知识（续）}{射影极限与双函子谱序列}
\noindent\textbf{第三卷第一分册第 7 至 8 页节录}\par
""" + projective + r"""
\clearpage
\noindent\textbf{第三卷第一分册第 34 至 35 页节录}\par
""" + upper + r"""
\clearpage
\noindent\textbf{第三卷第一分册第 40 至 41 页节录}\par
""" + lower + r"""
\clearpage
\noindent\textbf{第三卷第一分册第 61 页命题节录}\par
""" + ext + r"""
\par\bigskip\noindent\textbf{第三卷第二分册《勘误与增补（清单二）》A 部分节录}\par
\medskip\noindent\textbf{（$0_{\mathrm{III}}$，\hyperlink{coh:0:12.3.4}{12.3.4}）}\quad{}
""" + erratum
