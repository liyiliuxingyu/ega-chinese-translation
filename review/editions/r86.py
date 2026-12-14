"""Flat modules and the denominator choice in II 7.1.7."""
from delta import apply


def revise(book):
    return apply(book, 'r86')


def reader(book):
    def part(a,b):
        i=book.index(a)
        return book[i:book.index(b,i)].strip()+'\n'

    body=part('% ---- BEGIN c0_s10.tex ----','% ---- END c0_s10.tex ----')
    assert body.count(r'\egastatement{')==6 and body.count(r'\egapar{')==11
    assert body.count(r'\begin{proof}')==4 and body.count(r'\end{proof}')==4
    assert body.count(r'\tag{')==4 and body.count(r'\begin{tikzcd}')==1
    note=part(r'\typo{$0_{\mathrm{III}}$，\hyperlink{flat:0:10.2.7}','\n')
    note=note.replace(r'\typo{',r'\textbf{').replace(r'}{\hypertarget{',r'}\quad{\hypertarget{')
    correction=part(r'\Typo{$0_{\mathrm{III}}$，\hyperlink{flat:0:10.2.1}','\n')
    correction=correction.replace(r'\Typo{',r'\textbf{').replace(r'}\hypertarget{',r'}\quad\hypertarget{')
    toc=part(r'\textbf{\S\,10　平坦模的补充知识} &',r'\textbf{\S\,11　')
    other=part(r'\egastatement{7.1.7}{命题}'+'\n设 $A$ 为不为域的诺特整局部环',r'\egastatement{7.1.8}{推论}')
    bib=part(r'\bibitem[13]{b13}',r'\bibitem[14]{b14}').replace(r'\bibitem[13]{b13}','[13] ')
    assert toc.count(' & ')==4 and other.count(r'\begin{proof}')==1
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\setcounter{chapter}{0}
\setcounter{section}{9}
\markboth{第 0 章　预备知识（续）}{第 10 节　平坦模的补充知识}
"""+body+r"""
\par\bigskip
\begingroup\small
\noindent\textbf{第三卷第一分册原著目录（第 10 节各项）}\par
\begin{longtable}{@{}l@{\extracolsep{\fill}}r@{}}
\toprule
内容 & 原书页码\\\midrule
"""+toc+r"""\bottomrule
\end{longtable}
\bigskip
\noindent\textbf{第一卷书目节选}\par\medskip
\noindent """+bib+r"""
\bigskip
\noindent\textbf{作者勘误节选}\par\medskip
\noindent 第三卷第二分册，清单二 A，页眉 86，连续页码 218。\par\smallskip
\noindent """+note+r"""
\medskip
\noindent 第四章第四分册，清单三 A，原印第 345 页。\par\smallskip
\noindent """+correction+r"""
\endgroup
\clearpage
\setcounter{chapter}{2}
\markboth{第二卷（节选）}{离散赋值环的选取}
\noindent\textbf{第二卷（原印第 140 页节选）}\par
\noindent\textbf{选排说明。}（\hyperlink{flat:0:10.2.8}{10.2.8}）在应用以下命题时取 $L=K$。本次回核命题的假设及证明中分母的选取。\par
"""+other
