"""List III B, items 17–23 and their insertion points in chapter IV."""
from delta import apply

def revise(book):
    return apply(book,'r34')

def reader(book):
    def part(a,b,offset=0):
        i=book.index(a,offset)
        return book[i:book.index(b,i)].strip()+'\n'
    def head(n,pages):
        return ('\n'+r'\renewcommand{\newscope}{IV-'+str(n)+'}\n'
                +r'\Needspace{10\baselineskip}\section*{第四章第二分册，原印第'+pages+'页}\n')
    defs=part(r'\newcommand{\OrigPage}[1]',r'\noindent{\small\textbf{译者说明。}')
    src=r"""\setcounter{chapter}{4}
\interfootnotelinepenalty=10000
\markboth{清单三 B 第17至23项}{第四章第二分册对读}
\head{勘误与增补（清单三）}
\src{第四章第四分册，348至351}
\subsection*{B）正文的修改（第17至23项）}
"""+defs+part(r'\Corr{17}',r'\Corr{24}')
    start=book.index(r'\renewcommand{\newscope}{IV-3}')
    src+=head(3,'39')
    src+=part(r'\egas{3.1.10}{命题}',r'\noindent\textbf{作者增补。}',start)
    src+=head(3,'41至43')
    src+=part(r'\egas{3.2.4}{定义}',r'\egas{3.2.9}',start)
    src+=head(4,'54至55')
    src+=part(r'\egas{4.2.1}{命题}',r'\egas{4.2.1.4}',start)
    src+=head(4,'66')
    src+=r'\noindent\textit{以下仅录命题陈述。}'+'\n'
    src+=part(r'\egas{4.5.19}{命题}','\n\n',start)
    src+=head(5,'101至103')
    src+=part(r'\egas{5.6.11}{例}',r'\subsection{深度与性质',start)
    src+=head(6,'138')
    src+=part(r'\egas{6.2.3}{命题}',r'\noindent\textbf{作者后出增补。}',start)
    src+=head(6,'155')
    src+=part(r'\egap{6.10.1}',r'\egas{6.10.2}',start)
    return src
