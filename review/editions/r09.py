"""EGA I, §4. Author's errata, lists 1 and 2 A."""
from delta import apply

def revise(book):
    return apply(book, 'r09')

def reader(book):
    a=book.index('% BEGIN chapters/ch1_s4_1.tex')
    b=book.index('% END chapters/ch1_s4_5.tex',a)
    def entry(key):
        i=book.index(key)
        return book[i:book.index('\n',i)]+'\n'
    first=entry(r'\item[（I，4.4.5）]')
    second=entry(r'\newcommand{\typo}')+''.join(
        entry(r'\typo{I，'+number+'}') for number in ('4.2.2','4.4.3','4.5.5'))
    return r"""\setcounter{chapter}{1}
\setcounter{section}{3}
\markboth{第一章\quad 概形的语言}{子预概形与浸入态射}
\begin{center}
第一章\quad 原印第119至127页\quad 译校稿 R09\\
\small （4.1.1）至（4.5.5），附相关作者勘误
\end{center}
""" + book[a:b] + r"""
\Needspace{17\baselineskip}
\section*{勘误与增补（节选）}
\subsection*{清单一\quad 第二卷第221页}
\begin{description}
""" + first + r"""
\end{description}
\subsection*{清单二 A\quad 排印错误}
\noindent 第三卷第二分册，累计第217页
""" + second
