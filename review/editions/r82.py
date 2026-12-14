"""Chapter 0, section 9, with both author corrections and the qualification of 9.2.4."""
from delta import apply


def revise(book):
    return apply(book, 'r82')


def reader(book):
    def part(a,b):
        i=book.index(a)
        return book[i:book.index(b,i)].strip()+'\n'

    body=part('% ---- BEGIN c0_s09.tex ----','% ---- END c0_s09.tex ----')
    assert body.count(r'\egastatement{')==20 and body.count(r'\egapar{')==3
    assert body.count(r'\begin{proof}')==13 and body.count(r'\end{proof}')==13
    err=part(r'\newcommand{\errIII}',r'\errIII{1}')+part(r'\errIII{22}',r'\errIII{23}')
    err=err.replace(r'\hypertarget{errIII:#1}{}',r'\hypertarget{errIII:22}{}')
    typo=part(r'\Typo{$0_{\mathrm{III}}$，\hyperlink{para:0:9.1.2}',r'\Typo{$0_{\mathrm{III}}$，\hyperlink{para:0:10.2.1}')
    typo=typo.replace(r'\Typo{',r'\textbf{').replace('para:0:9.1.2','cons:0:9.1.2').replace('{}第12','{}　 第12')
    back=part(r'\chapter{第三卷第一部分术语索引}',r'\chapter{第三卷第一部分原著目录}')
    terms=[s for s in back.splitlines() if s.startswith(r'\newcommand{\termitem}') or
           (r'\termitem{' in s and r'\hyperlink{cons:0:9.' in s)]
    assert len(terms)==6
    toc=part(r'\textbf{\S\,9　可构造集} &',r'\textbf{\S\,10　平坦模的补充知识}')
    other=part(r'\egas{7.6.8}{引理}',r'\egas{7.6.10}{推论}')
    assert toc.count(' & ')==4 and other.count(r'\egas{')==2
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\setcounter{chapter}{0}
\setcounter{section}{8}
\markboth{第 0 章　预备知识（续）}{第 9 节　可构造集}
"""+body+r"""
\clearpage
\markboth{第三卷第一分册}{术语索引、目录与勘误节选}
\begingroup\small
\noindent\textbf{第三卷第一分册术语索引（第 9 节各项）}\par
"""+'\n'.join(terms)+r"""
\bigskip
\noindent\textbf{原著目录（第 9 节各项）}\par
\begin{longtable}{@{}l@{\extracolsep{\fill}}r@{}}
\toprule
内容 & 原书页码\\\midrule
"""+toc+r"""\bottomrule
\end{longtable}
\bigskip
\noindent\textbf{作者勘误节选}\par\medskip
\noindent 第三卷第二分册，清单二 B，页眉 89，连续页码 221。\par
"""+err+r"""
\medskip
\noindent 第四章第四分册，清单三 A，原印 345 页。\par\smallskip
\noindent """+typo+r"""
\endgroup
\clearpage
\markboth{第三卷第二分册}{可构造性与上半连续性判据的应用}
\renewcommand{\newscope}{III-2}
\noindent\textbf{第三卷第二分册（节选）}\par
\noindent\textbf{选排说明。}页眉 63，连续页码 195。以下两条各有一处引向第 9 节的条号，保留原引，另以译注指明所用判据。
"""+other
