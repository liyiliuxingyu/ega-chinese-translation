"""Spectral sequences of bicomplexes and hypercohomology, 0 III 11.3-4."""
from delta import apply


def revise(book):
    return apply(book, 'r94')


def reader(book):
    def part(a,b):
        i=book.index(a)
        return book[i:book.index(b,i)].strip()+'\n'

    body=part(r'\par\Needspace{10\baselineskip}'+'\n'+r'\subsection{双复形的谱序列}',r'\subsection{超上同调中的归纳极限}')
    assert body.count(r'\egastatement{')==3 and body.count(r'\egapar{')==9
    assert body.count(r'\begin{proof}')==3 and body.count(r'\end{proof}')==3
    assert body.count(r'\tag{')==12 and body.count(r'\begin{tikzcd}')==2
    body=body.replace(r'\egastatement{11.4.7}',r'\par\Needspace{24\baselineskip}\egastatement{11.4.7}')
    body=body.replace(r'\egapar{11.4.6}',r'\par\Needspace{18\baselineskip}\egapar{11.4.6}')
    toc=part(r'\hspace*{1em}11.3　双复形的谱序列 &',r'\hspace*{1em}11.5　')
    bib=''
    for n,short in [(2,'M'),(6,'T')]:
        a=r'\bibitem['+str(n)+']{b'+str(n)+'}'
        bib+=part(a,r'\bibitem['+str(n+1)+']{b'+str(n+1)+'}').replace(
            a,r'\par\smallskip\noindent\textbf{'+short+'} ['+str(n)+'] ')
    index=[l for l in book.splitlines() if (l.startswith((r'\notationitem{',r'\termitem{')) and any(r'{0，\hyperlink{ss:0:11.'+str(n)+'.' in l for n in [3,4])) or l.startswith((r'\newcommand{\notationitem}',r'\newcommand{\termitem}'))]
    assert len(index)==16 and toc.count(' & ')==2
    split=next(i for i,a in enumerate(index) if a.startswith(r'\newcommand{\termitem}'))
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\setcounter{chapter}{0}
\setcounter{section}{11}
\setcounter{subsection}{2}
\markboth{第 0 章　预备知识（续）}{第 11 节　同调代数的补充知识}
"""+body+r"""
\par\bigskip\Needspace{8\baselineskip}
\begingroup\small
\markboth{第三卷第一分册}{记号、术语、目录及书目节选}
\noindent\textbf{原著记号索引（11.3、11.4 各项）}\par
"""+'\n'.join(index[:split])+r"""
\clearpage
\noindent\textbf{原著术语索引（11.3、11.4 各项）}\par
"""+'\n'.join(index[split:])+r"""
\bigskip
\noindent\textbf{原著目录节选}\par
\begin{longtable}{@{}l@{\extracolsep{\fill}}r@{}}
\toprule
内容 & 原书页码\\\midrule
"""+toc+r"""\bottomrule
\end{longtable}
\bigskip
\noindent\textbf{第一卷书目节选（字母简记见原印第 5 页）}\par
"""+bib+r"""
\endgroup
"""
