"""EGA III.2, 6.7.1 to 6.7.6, global hyper-Tor and Künneth spectral sequences."""
from delta import apply


def revise(book):
    return apply(book, 'r170')


def reader(book):
    def part(a,b):
        i=book.index(a)
        return book[i:book.index(b,i)].strip()+'\n'

    body=part('% begin r170','% end r170')
    assert body.count(r'\egap{')==2 and body.count(r'\egas{')==4
    assert body.count(r'\begin{proof}')==2 and body.count(r'\end{proof}')==2
    assert body.count(r'\tag{')==7 and body.count(r'\hypertarget{hypt:3:')==13
    assert body.count(r'\hypertarget{orig:III.2:')==4
    assert body.count(r'\begin{tikzcd}')==1 and body.count(r'\arrow[')==4
    items=[part(k,'\n') for k in (r'$\mathfrak{T}or_n^S(f_1,f_2;\PP_\bullet^{(1)},\PP_\bullet^{(2)})$ & ',r'两个模层复形的整体超 Tor & ',r'Künneth 谱序列 & ')]
    bib=part(r'\bibitem[2]{b2}',r'\bibitem[3]{b3}').replace(r'\bibitem[2]{b2}',r'\noindent\textbf{M} [2] ')
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\setcounter{chapter}{3}
\setcounter{section}{6}
\setcounter{subsection}{6}
\renewcommand{\newscope}{III-2}
\markboth{第 III 章　凝聚层的上同调研究（续）}{第 6 节　局部与整体 Tor 函子及 Künneth 公式}
\hypertarget{orig:III.2:25}{}
"""+body+r"""
\par\Needspace{14\baselineskip}
\bigskip
\noindent\textbf{本分册记号、术语索引节选}\par
\small
\begin{longtable}{@{}l@{\extracolsep{\fill}}r@{}}
\toprule
记号或术语 & 原著条目\\\midrule
"""+''.join(items)+r"""\bottomrule
\end{longtable}
\bigskip
\noindent\textbf{第一卷书目节选}\par\smallskip
"""+bib
