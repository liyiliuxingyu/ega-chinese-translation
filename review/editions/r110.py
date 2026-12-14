"""Pullback, cup products and edge maps in sheaf cohomology, 0 III 12.1.4 to 12.1.7."""
from delta import apply


def revise(book):
    return apply(book, 'r110')


def reader(book):
    def part(a,b):
        i=book.index(a)
        return book[i:book.index(b,i)].strip()+'\n'

    body=part(r'\egapar{12.1.4}', '% ---- END c0_s12a')
    assert body.count(r'\egastatement{')==1 and body.count(r'\egapar{')==3
    assert body.count(r'\begin{tikzcd}')==14 and body.count(r'\end{tikzcd}')==14
    assert body.count(r'\tag{')==15 and body.count(r'\hypertarget{coh:0:')==19
    assert body.count(r'\hypertarget{orig:III.1:')==6
    bib=''
    for n,short in [(2,'M'),(4,'G'),(6,'T')]:
        a=r'\bibitem['+str(n)+']{b'+str(n)+'}'
        bib+=part(a,r'\bibitem['+str(n+1)+']{b'+str(n+1)+'}').replace(
            a,r'\par\smallskip\noindent\textbf{'+short+'} ['+str(n)+'] ')
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\setcounter{chapter}{0}
\setcounter{section}{12}
\setcounter{subsection}{1}
\markboth{第 0 章　预备知识（续）}{第 12 节　层上同调的补充知识}
\noindent\textbf{12.1　赋环空间上模层的上同调（续）}
\src{51、\hyperlink{orig:III.1:52}{52}、\hyperlink{orig:III.1:53}{53}、\hyperlink{orig:III.1:54}{54}、\hyperlink{orig:III.1:55}{55}、\hyperlink{orig:III.1:56}{56}、\hyperlink{orig:III.1:57}{57}}
"""+body+r"""
\bigskip
\begingroup\small
\noindent\textbf{第一卷书目节选}\par
"""+bib+r"""
\endgroup
"""
