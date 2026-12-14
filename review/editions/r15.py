"""EGA I, §§1.4–1.5 together with the author's correction to 1.4.1."""
from delta import apply

def revise(book):
    return apply(book, 'r15')

def reader(book):
    a=book.index('% BEGIN chapters/ch1_s1_4.tex')
    b=book.index('% END chapters/ch1_s1_5.tex',a)
    def entry(key):
        i=book.index(key)
        return book[i:book.index('\n',i)]+'\n'
    return r"""\setcounter{chapter}{1}
\setcounter{section}{1}
\setcounter{subsection}{3}
\markboth{第一章\quad 概形的语言}{仿射概形}
\begin{center}
第一章\quad 原印第90至93页\quad 译校稿 R15\\
\small （1.4.1）至（1.5.4），附相关作者勘误
\end{center}
""" + book[a:b] + r"""
\Needspace{6\baselineskip}
\section*{勘误与增补（节选）}
\subsection*{清单二 A\quad 第三卷第二分册累计第217页}
""" + entry(r'\newcommand{\typo}')+entry(r'\typo{I，1.4.1}')
