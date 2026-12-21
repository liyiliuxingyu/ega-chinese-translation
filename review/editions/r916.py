"""第一卷开集基上的预层、有限覆盖判据及图式和原注核验表。"""
from delta import apply


def revise(book):
    return apply(book, 'r916')


def reader(book):
    a = book.index(r'\hypertarget{orig:I:25}{}')
    body = book[a:book.index(r'\egapar{3.2.3}', a)]
    heading = r'\subsection{开集基上的预层}'
    body = body.replace(heading, r'\clearpage' + heading, 1)
    i = book.index(r'\hypertarget{errata:0:3.1.6}{}')
    one = book[book.rindex('\n', 0, i)+1:book.index('\n', i)]
    j = book.index(r'\hypertarget{errIIIA:0:3.2.1}{}')
    two = book[book.rindex(r'\newcommand{\typo}', 0, j):book.index('\n', j)]
    return r'''\let\cleardoublepage\clearpage
\setcounter{chapter}{0}
\setcounter{section}{3}
\setcounter{subsection}{1}
\markboth{第零章}{开集基上的预层}
\noindent\textbf{第一卷原印第 25 至 27 页节录}\par
''' + body + r'''
\par\bigskip\Needspace{10\baselineskip}
\noindent\textbf{作者勘误。第二卷第 217 页清单一节录}\par
''' + one + r'''
\par\medskip
\noindent\textbf{作者勘误。第三卷第二分册连续第 217 页清单二 A 节录}\par
''' + two + '\n'
