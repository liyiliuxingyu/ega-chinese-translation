"""第一卷有理函数层的拉回。"""
from delta import apply


def revise(book):
    return apply(book, 'r1032')


def reader(book):
    a = book.index(r'\egapar{7.3.1}',book.index('% BEGIN chapters/ch1_s7_3.tex'))
    z = book.index('% begin r1032',a)
    j = book.index(r'\hypertarget{errata:I:7.3.8}',z)
    i = book.rindex(r'\noindent\textbf',z,j)
    k = book.index(r'\par\addvspace',j)
    return r'''\let\cleardoublepage\clearpage
\raggedbottom
\setcounter{chapter}{1}
\markboth{第一卷}{有理函数层的拉回}
\noindent\textbf{第一卷　有理函数层}\par
\hypertarget{orig:I:161}{}
\src{\hyperlink{orig:I:161}{161}、\hyperlink{orig:I:162}{162}、\hyperlink{orig:I:163}{163}}
''' + book[a:z] + r'''
\par\medskip\Needspace{12\baselineskip}
\noindent\textbf{第二卷《勘误与增补》清单一所载改文}\par
\hypertarget{orig:II:221}{}
\src{\hyperlink{orig:II:221}{221}、\hyperlink{orig:II:222}{222}}
''' + book[i:k] + book[z:book.index('% end r1032',z)]
