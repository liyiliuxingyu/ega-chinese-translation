"""Spectral sequences and filtered complexes, 0 III 11.1-2."""
from delta import apply


def revise(book):
    return apply(book, 'r90')


def reader(book):
    def part(a,b):
        i=book.index(a)
        return book[i:book.index(b,i)].strip()+'\n'

    body=part('% ---- BEGIN c0_s11a.tex ----',r'\subsection{双复形的谱序列}')
    assert body.count(r'\egastatement{')==3 and body.count(r'\egapar{')==11
    assert body.count(r'\begin{proof}')==2 and body.count(r'\end{proof}')==2
    assert body.count(r'\tag{')==3 and body.count(r'\begin{tikzcd}')==2
    note=part(r'\typo{$0_{\mathrm{III}}$，\hyperlink{ss:0:11.1.1}','\n')
    note=note.replace(r'\typo{',r'\textbf{').replace(r'}{\hypertarget{',r'}\quad{\hypertarget{')
    corr=part(r'\newcommand{\Corr}',r'\noindent{\small\textbf{译者说明。}下列改动')+part(
        r'\Corr{1}{$0_{\mathrm{III}}$，\hyperlink{ss:0:11.1.6}',r'\Corr{2}{III，3.4}')
    toc=part(r'\textbf{\S\,11　同调代数的补充知识} &',r'\hspace*{1em}11.3　')
    bib=''
    for n,short in [(2,'M'),(4,'G'),(6,'T')]:
        a=r'\bibitem['+str(n)+']{b'+str(n)+'}'
        bib+=part(a,r'\bibitem['+str(n+1)+']{b'+str(n+1)+'}').replace(
            a,r'\par\smallskip\noindent\textbf{'+short+'} ['+str(n)+'] ')
    index=[l for l in book.splitlines() if (l.startswith((r'\notationitem{',r'\termitem{')) and r'{0，\hyperlink{ss:0:11.' in l) or l.startswith((r'\newcommand{\notationitem}',r'\newcommand{\termitem}'))]
    assert len(index)==18 and toc.count(' & ')==3 and corr.count(r'\Corr{')==1
    split=next(i for i,a in enumerate(index) if a.startswith(r'\newcommand{\termitem}'))
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\setcounter{chapter}{0}
\setcounter{section}{10}
\markboth{第 0 章　预备知识（续）}{第 11 节　同调代数的补充知识}
"""+body+r"""
\clearpage
\begingroup\small
\markboth{第三卷第一分册}{记号、术语及目录节选}
\noindent\textbf{原著记号索引（11.1、11.2 各项）}\par
"""+'\n'.join(index[:split])+r"""
\bigskip
\noindent\textbf{原著术语索引（11.1、11.2 各项）}\par
"""+'\n'.join(index[split:])+r"""
\bigskip
\noindent\textbf{原著目录节选}\par
\begin{longtable}{@{}l@{\extracolsep{\fill}}r@{}}
\toprule
内容 & 原书页码\\\midrule
"""+toc+r"""\bottomrule
\end{longtable}
\clearpage
\markboth{书目及勘误节选}{谱序列}
\noindent\textbf{第一卷书目节选（字母简记见原印第 5 页）}\par
"""+bib+r"""
\bigskip
\noindent\textbf{作者勘误节选}\par\medskip
\noindent 第三卷第二分册，清单二 A，页眉 86，连续页码 218。\par\smallskip
\noindent """+note+r"""
\medskip
\noindent 第四章第四分册，清单三 B，原印第 347 页。\par\smallskip
"""+corr+r"""
\endgroup
"""
