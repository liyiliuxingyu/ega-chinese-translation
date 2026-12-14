"""EGA III.2, 7.4, tensor complexes, representability and completion."""
from delta import apply


def revise(book):
    return apply(book, 'r198')


def reader(book):
    def part(a,b):
        i=book.index(a)
        return book[i:book.index(b,i)].strip()+'\n'

    body=part('% begin r198','% end r198')
    assert body.count(r'\egap{')==1 and body.count(r'\egas{')==8
    assert body.count(r'\tag{')==7 and body.count(r'\hypertarget{cov:3:')==16
    assert body.count(r'\hypertarget{orig:III.2:')==4
    assert body.count(r'\begin{tikzcd}')==1 and body.count(r'\arrow[')==9
    assert body.count(r'\subsection{')==1
    a=r'\bibitem[2]{b2}'
    bib=part(a,r'\bibitem[3]{b3}').replace(a,r'\par\smallskip\noindent\textbf{M} [2] ')
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\setcounter{chapter}{3}
\setcounter{section}{7}
\setcounter{subsection}{3}
\renewcommand{\newscope}{III-2}
\markboth{第 III 章　凝聚层的上同调研究（续）}{第 7 节　模的协变同调函子中的基变换研究}
\hypertarget{orig:III.2:53}{}
"""+body+r"""
\par\Needspace{6\baselineskip}
\small
\noindent\textbf{第一卷书目节选}\par\smallskip
"""+bib+r"""
\par\smallskip\noindent\textbf{清单三 A 节选}\par
\providecommand{\Typo}[1]{\noindent\textbf{（#1）}\quad}
"""+part(r'\hypertarget{ErrIV:A747}{}','\n')
