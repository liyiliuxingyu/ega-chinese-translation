"""EGA I. Front leaves, Chapter I synopsis, and end of original contents."""
from delta import apply


def revise(book):
    return apply(book, 'r74')


def reader(book):
    def part(a, b):
        start = book.index(a)
        return book[start:book.index(b, start)].strip() + '\n'

    cover = part(r'\noindent\textbf{原扉页与版权页的出版信息。}', '% END colophon.tex')
    leaf = part('% BEGIN copyright.tex', '% END copyright.tex')
    intro = part(r'\chapter{概形的语言}\hypertarget{orig:I:79}', '% END chapters/ch1_intro.tex')
    bib = part(r'\bibitem[1]{b1}', r'\bibitem[2]{b2}') + part(r'\bibitem[9]{b9}', r'\bibitem[10]{b10}')
    ending = part('% EGAI.pdf 227 / 原印 228', r'\end{longtable}')
    imprint = part(r'\src{\hyperlink{orig:I:228}{228}}', r'\clearpage')
    assert cover.count(' -- cycle') == 12
    assert intro.count(r'\item[') == 10 and intro.count(r'\cite{') == 2
    assert ending.count('&') == 8
    return (r"""\let\cleardoublepage\clearpage
\raggedbottom
""" + leaf.replace(r'\chapter{', r'\chapter*{', 1) + r"""
\clearpage
\markboth{第一卷原扉页与版权页}{第一卷原扉页与版权页}
""" + cover + r"""
\setcounter{chapter}{0}
""" + intro + r"""
\clearpage
\markboth{第一卷参考文献与原著目录}{第一卷书末出版记载}
\begingroup\small
\noindent\textbf{第一卷原著参考文献（节选）}\par\smallskip
\noindent\textbf{选排说明。}本页仅录第 I 章提要后所引的两条文献及原目录末八项。书目位于底本文件第 213 页，未印页码。下表所列为原目录页码。
\begin{list}{}{\setlength{\leftmargin}{2.2em}\setlength{\labelwidth}{1.6em}}
\small
""" + bib + r"""
\end{list}
\medskip\noindent\textbf{第一卷原著目录（末页）}\par
\begin{longtable}{@{}l@{\extracolsep{\fill}}r@{}}
\toprule
""" + ending + r"""\bottomrule
\end{longtable}
\medskip\noindent\textbf{第一卷书末出版记载}\par\smallskip
""" + imprint + r'\endgroup' + '\n')
