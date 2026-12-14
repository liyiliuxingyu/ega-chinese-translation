"""EGA III.2, 6.2.1 through 6.2.7 and the related notation in 0 III 12.4."""
from delta import apply


def revise(book):
    return apply(book, 'r150')


def reader(book):
    def part(a,b):
        i=book.index(a)
        return book[i:book.index(b,i)].strip()+'\n'

    body=part('% begin r150','% end r150')
    assert body.count(r'\egap{')==3 and body.count(r'\egas{')==4
    assert body.count(r'\begin{proof}')==4 and body.count(r'\end{proof}')==4
    assert body.count(r'\begin{tikzcd}')==2 and body.count(r'\end{tikzcd}')==2
    assert body.count(r'\tag{')==3 and body.count(r'\hypertarget{hypt:3:')==10
    assert body.count(r'\hypertarget{orig:III.2:')==3
    assert body.count(r'\arrow[')==7
    assert r'\mathcal H^n_f(\K^\bullet)' in body
    assert r'\mathcal H^p_f(\K^\bullet)' in book
    assert r'\mathcal H_f^p(\K^\bullet)' in book
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\setcounter{chapter}{3}
\setcounter{section}{6}
\setcounter{subsection}{1}
\renewcommand{\newscope}{III-2}
\markboth{第 III 章　凝聚层的上同调研究（续）}{第 6 节　局部与整体 Tor 函子及 Künneth 公式}
\hypertarget{orig:III.2:6}{}
"""+body
