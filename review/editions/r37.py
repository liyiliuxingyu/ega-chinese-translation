"""List III B, 30–36. The withdrawn curve example precedes its replacement in book."""
from delta import apply

def revise(book):
    return apply(book,'r37')

def reader(book):
    def part(a,b,offset=0):
        i=book.index(a,offset)
        return book[i:book.index(b,i)].strip()+'\n'
    def head(scope,pages):
        return ('\n'+r'\renewcommand{\newscope}{IV-'+scope+'}\n'
                +r'\Needspace{10\baselineskip}\section*{第四章第三分册，原印第'+pages+'页}\n')
    defs=part(r'\newcommand{\OrigPage}[1]',r'\noindent{\small\textbf{译者说明。}')
    src=r"""\setcounter{chapter}{4}
\interfootnotelinepenalty=10000
\markboth{清单三 B 第30至36项}{第四章第三分册对读}
\head{勘误与增补（清单三）}
\src{第四章第四分册，352至357}
\subsection*{B）正文的修改（第30至36项）}
"""+defs+part(r'\Corr{30}',r'\Corr{37}')
    start=book.index(r'\renewcommand{\newscope}{IV-8}')
    src+=head('8','48')
    src+=part(r'\egas{8.12.10}{推论}',r'\egas{8.12.12}',start)
    src+=head('10','103至104')
    src+=part(r'\egas{10.4.11}',r'\egas{10.4.12}',start)
    src+=head('11','141')
    src+=r'\noindent\textit{初印部分加上作者后出的分项号。第（ii）项及其证明见前录清单三 B \hyperlink{err3b:32}{第32项}。}'+'\n'
    src+=part(r'\egas{11.3.14}',r'\noindent\textit{作者后出增补',start)
    src+=part(r'（i）显然可设 $Y=\Spec(A)$，$A$ 为几何单支的局部整环',r'\noindent\textit{（ii）的证明',start)
    src+=head('12','176至177')
    src+=r'\noindent\textit{先录（12.1.1.5）的陈述，再录（12.1.2，i）的初印文字。}'+'\n'
    src+=part(r'\egas{12.1.1.5}','\n\n',start)
    src+=part(r'\egas{12.1.2}',r'\noindent\textbf{作者后出勘误',start).replace('以下补入其更正和替代例。','更正和替代例已列于前。')
    src+=head('13-15','190至191')
    src+=part(r'\subsection{局部等维态射：不可约预概形',r'\egas{13.2.3}',start).replace(r'\subsection{',r'\subsection*{13.2\quad ')
    src+=head('13-15','194至195')
    src+=part(r'\egas{13.2.12}',r'原证如下。a',start).replace(r'\subsection{',r'\subsection*{13.3\quad ')
    src+=r'\par\medskip\noindent\textit{以下附（13.3.1）原证之后的校记。}\par'+'\n'
    src+=part(r'\noindent\textit{译者校记。} 按原陈述，$Y_\alpha$',r'\egas{13.3.2}',start)
    src+=head('13-15','196至197')
    src+=part(r'\egas{13.3.2}',r'\egas{13.3.3}',start)
    src+=head('13-15','198至200')
    src+=part(r'\egas{13.3.7}',r'\egas{13.3.8}',start)
    src+=part(r'\egas{13.3.9}',r'\section{普遍开态射}',start)
    src+=r'\Needspace{9\baselineskip}\subsection*{第14节导言（首段）}'+'\n'
    src+=part('第14、15节研究普遍开态射','第15节研究局部有限型',start)
    return src
