"""第二卷去顶点锥上同构的延拓。"""
from delta import apply


def revise(book):
    return apply(book, 'r1024')


def reader(book):
    import re
    a = book.index(r'\egapar{8.12.1}',book.index('% BEGIN text/ch2.tex'))
    k = book.index('% end r1024',a)
    part = r'''\let\cleardoublepage\clearpage
\raggedbottom
\setcounter{chapter}{2}
\markboth{第二卷}{去顶点锥上同构的延拓}
\noindent\textbf{第二卷　射影锥上拟凝聚层的比较}\par
\hypertarget{orig:II:191}{}
\src{\hyperlink{orig:II:191}{191}、\hyperlink{orig:II:192}{192}、\hyperlink{orig:II:193}{193}、\hyperlink{orig:II:194}{194}}
''' + book[a:k]
    part = part.replace(r'\hyperlink{para:2:',r'\hyperlink{sample:II:')
    part = part.replace(r'\par\smallskip\noindent\emph{何时得到原文',
                        r'\par\medskip\Needspace{16\baselineskip}\noindent\emph{何时得到原文')
    return re.sub(r'\\ega(?:statement\{([\d.]+)\}\{[^{}]+\}|par\{([\d.]+)\})',
        lambda m:m[0]+r'\hypertarget{sample:II:'+(m[1] or m[2])+r'}{}\ignorespaces',part)
