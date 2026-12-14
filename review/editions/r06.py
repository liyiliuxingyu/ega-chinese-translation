"""EGA I, 3.4–3.7, with errata II A and author revisions 5 and 6."""
from delta import apply

def revise(book):
    return apply(book, 'r06')

def reader(book):
    i=book.index('% BEGIN chapters/ch1_s3_4.tex')
    j=book.index('% END chapters/ch1_s3_7.tex',i)
    def line(key):
        start=book.index(key)
        return book[start:book.index('\n',start)]+'\n'
    typographical=line(r'\newcommand{\typo}')+''.join(
        line(r'\typo{I，'+n+'}') for n in ('3.4.5','3.4.8','3.5.1','3.7.2'))
    mods=book[book.index(r'\errIII{5}'):book.index(r'\errIII{7}')]
    for n in ('5','6'):
        mods=mods.replace(r'\errIII{'+n+'}', r'\par\smallskip\noindent\hypertarget{errIII:'+n+r'}{}\textbf{（$\operatorname{Err}_{\mathrm{III}}$，'+n+r'）}\quad ')
    return r"""\setcounter{chapter}{1}
\setcounter{section}{3}
\setcounter{subsection}{3}
\markboth{第一章\quad 概形的语言}{预概形的积}
\begin{center}
{\Large\bfseries 预概形的积（续）}\par\medskip
第一章\quad 原印第111至119页\quad 译校稿 R06\\
\small （3.4.1）至（3.7.3），附清单二相关条目
\end{center}
""" + book[i:j] + r"""
\clearpage
\markboth{勘误与增补}{清单二（节选）}
\section*{勘误与增补（清单二节选）}
\noindent 第三卷第二分册，累计第217、219页
\subsection*{A\quad 排印错误}
""" + typographical + r"""
\subsection*{B\quad 正文修改}
""" + mods
