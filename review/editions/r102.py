"""Hyperhomology of double complexes and simplicial cohomology, 0 III 11.7-8."""
from delta import apply


def revise(book):
    return apply(book, 'r102')


def reader(book):
    def part(a,b):
        i=book.index(a)
        return book[i:book.index(b,i)].strip()+'\n'

    body=part(r'\par\Needspace{10\baselineskip}'+'\n'+r'\subsection{函子相对于双复形 $K_{\bullet\bullet}$ 的超同调}',r'\subsection{关于有限型复形的一个引理}')
    assert body.count(r'\egastatement{')==6 and body.count(r'\egapar{')==7
    assert body.count(r'\begin{proof}')==4 and body.count(r'\end{proof}')==4
    assert body.count(r'\begin{tikzcd}')==1 and body.count(r'\end{tikzcd}')==1
    assert body.count(r'\tag{')==2 and body.count(r'\hypertarget{ss:0:')==15
    toc=part(r'\hspace*{1em}11.7　函子相对于双复形 $K_{\bullet\bullet}$ 的超同调 &',r'\hspace*{1em}11.9　')
    note=part(r'\typo{$0_{\mathrm{III}}$，\hyperlink{ss:0:11.8.6}','\n')
    note=note.replace(r'\typo{',r'\textbf{').replace(r'}{\hypertarget{',r'}\quad{\hypertarget{')
    note+=part(r'\errIII{23}在（$0_{\mathrm{III}}$，\hyperlink{ss:0:11.7.3}', '\n').replace(r'\errIII{23}', r'\par\smallskip\noindent\hypertarget{errIII:23}{}\textbf{（$\operatorname{Err}_{\mathrm{III}}$，23）}\quad ')
    bib=''
    for n,short in [(2,'M'),(4,'G')]:
        a=r'\bibitem['+str(n)+']{b'+str(n)+'}'
        bib+=part(a,r'\bibitem['+str(n+1)+']{b'+str(n+1)+'}').replace(
            a,r'\par\smallskip\noindent\textbf{'+short+'} ['+str(n)+'] ')
    index=[l for l in book.splitlines() if (l.startswith((r'\notationitem{',r'\termitem{')) and any(s in l for s in ['ss:0:11.7.', 'ss:0:11.8.'])) or l.startswith((r'\newcommand{\notationitem}',r'\newcommand{\termitem}'))]
    assert len(index)==12 and toc.count(' & ')==2
    split=next(i for i,a in enumerate(index) if a.startswith(r'\newcommand{\termitem}'))
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\setcounter{chapter}{0}
\setcounter{section}{11}
\setcounter{subsection}{6}
\markboth{第 0 章　预备知识（续）}{第 11 节　同调代数的补充知识}
"""+body+r"""
\clearpage
\begingroup\small
\markboth{第三卷第一分册}{记号、术语、目录、书目及作者勘误节选}
\noindent\textbf{原著记号索引（11.7、11.8 各项）}\par
"""+'\n'.join(index[:split])+r"""
\bigskip
\noindent\textbf{原著术语索引（11.7、11.8 各项）}\par
"""+'\n'.join(index[split:])+r"""
\bigskip
\noindent\textbf{原著目录节选}\par
\begin{longtable}{@{}l@{\extracolsep{\fill}}r@{}}
\toprule
内容 & 原书页码\\\midrule
"""+toc+r"""\bottomrule
\end{longtable}
\bigskip
\noindent\textbf{第一卷书目节选}\par
"""+bib+r"""
\bigskip
\noindent\textbf{第三卷第二分册《勘误与增补》清单二 A、B 节选}\par\smallskip
\noindent
"""+note+r"""
\endgroup
"""
