"""EGA I, §1.1–1.3 and author corrections from II and III."""
from delta import apply

def revise(book):
    return apply(book, 'r14')

def reader(book):
    a=book.index('% BEGIN chapters/ch1_s1_1.tex')
    b=book.index('% END chapters/ch1_s1_3.tex',a)
    def entry(key):
        i=book.index(key)
        return book[i:book.index('\n',i)]+'\n'
    first=''.join(entry(r'\item[（I，'+n+'）]') for n in ('1.2.1','1.2.7'))
    second=entry(r'\newcommand{\typo}')+entry(r'\typo{I，1.1.15}')
    return r"""\setcounter{chapter}{1}
\setcounter{section}{0}
\markboth{第一章\quad 概形的语言}{仿射概形}
\begin{center}
第一章\quad 原印第80至90页\quad 译校稿 R14\\
\small （1.1.1）至（1.3.14），附相关作者勘误
\end{center}
""" + book[a:b] + r"""
\Needspace{15\baselineskip}
\section*{勘误与增补（节选）}
\subsection*{清单一\quad 第二卷第217页}
\begin{description}
""" + first + r"""
\end{description}
\subsection*{清单二 A\quad 第三卷第二分册累计第217页}
""" + second
