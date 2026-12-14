"""List III B, 37–43. Read the full Chevalley criterion with the errata."""
from delta import apply

def revise(book):
    return apply(book,'r39')

def reader(book):
    def part(a,b):
        i=book.index(a)
        return book[i:book.index(b,i)].strip()+'\n'
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-13-15}
\markboth{清单三 B 第37至43项}{谢瓦莱判据}
\head{勘误与增补（清单三）}
\src{第四章第四分册，357}
\subsection*{B）正文的修改（第37至43项）}
""" + part(r'\newcommand{\OrigPage}[1]',r'\noindent{\small\textbf{译者说明。}') + part(r'\Corr{37}',r'\Corr{44}') + r"""
\section*{第四章第一分册，原印第249至250页}
\renewcommand{\newscope}{IV-1}
""" + part(r'\egas{1.10.2}{推论}',r'\egas{1.10.4}') + r"""
\renewcommand{\newscope}{IV-13-15}
\section*{第四章第三分册，原印第199至200页}
""" + part('第14、15节研究普遍开态射','第15节研究局部有限型') + r"""
\section*{第四章第三分册，原印第209至216页}
\subsection*{14.4\quad 普遍开态射的谢瓦莱判据}
""" + part(r'\egas{14.4.1}{定理}',r'\subsection{普遍开态射与拟截面}').replace(
        r'（1.10.3）。作基变换',r'（1.10.3）。\par 作基变换')
