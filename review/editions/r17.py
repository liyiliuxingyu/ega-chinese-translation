"""I §6, with its two errata and the original first-volume bibliography."""
from delta import apply

def revise(book):
    return apply(book,'r17')

def reader(book):
    def entry(key):
        i=book.index(key)
        return book[i:book.index('\n',i)]+'\n'
    a=book.index('% BEGIN chapters/ch1_s6_1.tex')
    b=book.index('% END chapters/ch1_s6_6.tex',a)
    body=book[a:b]
    c=book.index('% BEGIN bibliography.tex')
    d=book.index('% END bibliography.tex',c)
    return r"""\setcounter{chapter}{1}
\setcounter{section}{5}
\markboth{第一章\quad 概形的语言}{有限性条件}
\begin{center}
第一章\quad 原印第140至155页\quad 译校稿 R17\\
\small （6.1.1）至（6.6.8），附相关作者勘误及第一卷参考文献
\end{center}
""" + body + r"""
\par\bigskip\Needspace{14\baselineskip}
\markboth{勘误与增补}{清单一、二（节选）}
\section*{勘误与增补（节选）}
\subsection*{清单一\quad 第二卷第221页}
\begin{description}
""" + entry(r'\item[（I，6.3.2.1）]') + r"""
\end{description}
\subsection*{清单二 A\quad 排印错误}
\noindent 第三卷第二分册，累计第217页
""" + entry(r'\newcommand{\typo}') + entry(r'\typo{I，6.4.2}') + r"""
\let\cleardoublepage\clearpage\backmatter
""" + book[c:d]
