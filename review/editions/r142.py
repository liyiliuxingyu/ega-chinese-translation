"""Adic finiteness and localization, 0 III 13.7.7-8 and Err III 24."""
from delta import apply


def revise(book):
    return apply(book, 'r142')


def reader(book):
    def part(a,b):
        i=book.index(a)
        return book[i:book.index(b,i)].strip()+'\n'

    body=part(r'% begin r142',r'% ---- END c0_s13c.tex ----')
    assert body.count(r'\egastatement{')==3 and body.count(r'\egapar{')==1
    assert body.count(r'\begin{proof}')==1 and body.count(r'\end{proof}')==1
    assert body.count(r'\eproof')==1 and body.count(r'\finishproof')==1
    assert body.count(r'\tag{')==3 and body.count(r'\hypertarget{lim:0:')==7
    assert body.count(r'\hypertarget{orig:III.1:')==2
    cmd=part(r'\newcommand{\errIII}', '\n')
    err=part(r'\errIII{24}',r'\errIII{25}')
    assert err.count(r'\hyperlink{orig:III.1:78}')==2
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\setcounter{chapter}{0}
\setcounter{section}{13}
\setcounter{subsection}{7}
\markboth{第 0 章　预备知识（续）}{第 13 节　同调代数中的射影极限}
\hypertarget{orig:III.1:77}{}
"""+body+r"""
\clearpage
\markboth{第三卷第二分册}{勘误与增补（清单二）}
\noindent\textbf{勘误与增补（清单二）节选}\par
"""+cmd+err
