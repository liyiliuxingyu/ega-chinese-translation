"""List III B, items 24–29 and corresponding text from IV.2 and IV.3."""
from delta import apply

def revise(book):
    return apply(book,'r35')

def reader(book):
    def part(a,b,offset=0):
        i=book.index(a,offset)
        return book[i:book.index(b,i)].strip()+'\n'
    def head(n,pages):
        f='第三' if n==8 else '第二'
        return ('\n'+r'\renewcommand{\newscope}{IV-'+str(n)+'}\n'
                +r'\Needspace{10\baselineskip}\section*{第四章'+f+'分册，原印第'+pages+'页}\n')
    defs=part(r'\newcommand{\OrigPage}[1]',r'\noindent{\small\textbf{译者说明。}')
    src=r"""\setcounter{chapter}{4}
\interfootnotelinepenalty=10000
\widowpenalty=10000
\markboth{清单三 B 第24至29项}{第四章第二、三分册对读}
\head{勘误与增补（清单三）}
\src{第四章第四分册，351至352}
\subsection*{B）正文的修改（第24至29项）}
"""+defs+part(r'\Corr{24}',r'% END B19.tex')
    start=book.index(r'\renewcommand{\newscope}{IV-6}')
    src+=head(6,'174至176')
    src+=part(r'\egas{6.14.4}{命题}',r'\egas{6.14.5}',start)
    src+=head(7,'203')
    src+=part(r'\egas{7.4.8}{附注}',r'\subsection{\texorpdfstring{$P$}{P}-态射的一个判据}',start)
    src+=head(7,'217')
    src+=r'\noindent\textit{以下录（7.8.4）第（v）、（vi）项。}\par'+'\n'
    src+=part(r'（v）R.~Kiehl',r'\egap{7.8.5}',start)
    src+=head(8,'37')
    src+=part(r'\egas{8.10.3}{命题}',r'\egas{8.10.4}',start)
    src+=head(8,'44至45')
    src+=part(r'\egas{8.12.3}{命题}',r'\egap{8.12.5}',start)
    src+=head(8,'47')
    src+=part(r'\egas{8.12.8}{推论}',r'\egas{8.12.9}',start)
    return src
