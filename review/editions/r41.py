"""List III B, 44 to 52, with both proofs of 15.6.3 and the sections on torsion."""
from delta import apply

def revise(book):
    return apply(book,'r41')

def reader(book):
    def part(a,b):
        i=book.index(a)
        return book[i:book.index(b,i)].strip()+'\n'
    def head(scope,pages):
        return ('\n'+r'\renewcommand{\newscope}{IV-'+scope+'}\n'
                +r'\Needspace{9\baselineskip}\section*{第四章'+pages+'}\n')
    defs=part(r'\newcommand{\OrigPage}[1]',r'\noindent{\small\textbf{译者说明。}')
    src=r"""\setcounter{chapter}{4}
\markboth{清单三 B 第44至52项}{沿截面的连通分支和无挠模}
\head{勘误与增补（清单三）}
\src{第四章第四分册，357至358}
\subsection*{B）正文的修改（第44至52项）}
"""+defs+part(r'\Corr{44}',r'\Corr{53}')
    src+=head('13-15','第三分册，原印第234至235页')
    src+=part(r'\egas{15.5.6}{引理}',r'\egas{15.5.7}')
    src+=head('13-15','第三分册，原印第236至241页')
    src+=part(r'\egas{15.6.1}{命题}',r'\egas{15.6.8}')
    src+=head('20','第四分册，原印第227至228页')
    src+=part(r'\egap{20.1.2}',r'\egap{20.1.8}')
    src+=head('20','第四分册，原印第235至236页')
    src+=part(r'\egas{20.2.13}{注记}',r'\egas{20.2.15}')
    src+=head('20','第四分册，原印第252至253页')
    src+=part(r'\egap{20.6.1}',r'\egas{20.6.5}')
    return src
