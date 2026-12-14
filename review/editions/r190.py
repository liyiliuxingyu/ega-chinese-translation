"""EGA III.2, 7.1 and 7.2, scalar extension and tensor functors."""
from delta import apply


def revise(book):
    return apply(book, 'r190')


def reader(book):
    def part(a,b):
        i=book.index(a)
        return book[i:book.index(b,i)].strip()+'\n'

    body=part('% begin r190','% end r190')
    assert body.count(r'\egap{')==7 and body.count(r'\egas{')==6
    assert body.count(r'\tag{')==7 and body.count(r'\hypertarget{cov:3:')==20
    assert body.count(r'\hypertarget{orig:III.2:')==5
    assert body.count(r'\begin{tikzcd}')==6 and body.count(r'\arrow[')==35
    assert body.count(r'\subsection{')==2
    items=[part(k,'\n') for k in (r'$\mathbf{Ab}$、$\mathbf{Ab}_A$ & ',r'$T_{(B)}$、$T^{(B)}$、',r'$t_M$ & \hyperlink{cov:3:',r'$T_{\mathfrak p}$ & ',r'协变加性函子的标量扩张 & ')]
    bib=''
    for n,m in [(2,'M'),(6,'T')]:
        a=r'\bibitem['+str(n)+']{b'+str(n)+'}'
        bib+=part(a,r'\bibitem['+str(n+1)+']{b'+str(n+1)+'}').replace(
            a,r'\par\smallskip\noindent\textbf{'+m+'} ['+str(n)+'] ')
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\setcounter{chapter}{3}
\setcounter{section}{6}
\renewcommand{\newscope}{III-2}
\markboth{第 III 章　凝聚层的上同调研究（续）}{第 7 节　模的协变同调函子中的基变换研究}
\hypertarget{orig:III.2:43}{}
"""+body+r"""
\par\Needspace{15\baselineskip}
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
