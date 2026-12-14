"""EGA III.2, 6.6, global hyper-Tor over an affine base."""
from delta import apply


def revise(book):
    return apply(book, 'r166')


def reader(book):
    def part(a,b):
        i=book.index(a)
        return book[i:book.index(b,i)].strip()+'\n'

    body=part('% begin r166','% end r166')
    assert body.count(r'\egap{')==8 and body.count(r'\egas{')==0
    assert body.count(r'\begin{proof}')==0 and body.count(r'\end{proof}')==0
    assert body.count(r'\tag{')==2 and body.count(r'\hypertarget{hypt:3:')==10
    assert body.count(r'\hypertarget{orig:III.2:')==4
    items=[part(k,'\n') for k in (r'$\mathbf H^{-n}(\mathfrak U^{(i)},\PP_\bullet^{(i)})$、',r'$\bTor_n^A(L_{\bullet\bullet}^{(1)},L_{\bullet\bullet}^{(2)})$、',r'$\lTor_n^S(\mathfrak U^{(1)},\mathfrak U^{(2)};\F^{(1)},\F^{(2)})$、',r'$\mathfrak{T}or_n^S(f_1,f_2;\PP_\bullet^{(1)},\PP_\bullet^{(2)})$ & ',r'两个模层复形的整体超 Tor & ')]
    bib=part(r'\bibitem[4]{b4}',r'\bibitem[5]{b5}').replace(r'\bibitem[4]{b4}',r'\noindent\textbf{G} [4] ')
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\setcounter{chapter}{3}
\setcounter{section}{6}
\setcounter{subsection}{5}
\renewcommand{\newscope}{III-2}
\markboth{第 III 章　凝聚层的上同调研究（续）}{第 6 节　局部与整体 Tor 函子及 Künneth 公式}
\hypertarget{orig:III.2:21}{}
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
