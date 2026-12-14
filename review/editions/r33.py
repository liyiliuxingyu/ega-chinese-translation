"""Errata III B 9–16. Juxtapose changed lines and the proof of 20.4.8."""
from delta import apply

def revise(book):
    return apply(book,'r33')

def reader(book):
    def part(a,b):
        i=book.index(a)
        return book[i:book.index(b,i)].rstrip()+'\n'
    def row(a):
        return part(a,'\n')
    return r"""\setcounter{chapter}{0}
\renewcommand{\newscope}{0-IV}
\markboth{清单三 B 第9至16项}{原印与作者改文}
\head{勘误与增补（清单三）}
\src{第四章第四分册，347—348}
\subsection*{B）正文的修改（续）}
""" + row(r'\newcommand{\OrigPage}') + part(r'\newcommand{\Corr}[2]',r'\noindent{\small\textbf{译者说明。}') + part(r'\Corr{9}',r'\Corr{17}') + r"""
\section*{第四章第一分册正文对读（节选）}
\src{110—111}
""" + part(r'\egas{19.8.3}',r'\egas{19.8.5}') + r"""
\src{117、119}
""" + part(r'\egas{20.1.2}',r'\egas{20.1.3}') + part(r'\egap{20.2.1}',r'于是 $(A,B,L)') + r"""
\src{125—126}
""" + part(r'\egas{20.4.6}',r'\egas{20.4.9}') + r"""
\src{127}
\egas{20.4.13}{例（节选）}
""" + part(r'$(iv)$ 设 $A\subseteq B$ 为整环',r'\egas{20.4.14}') + r"""
\src{189}
\egas{22.2.7}{注记（节选）}
""" + row(r'（i）设 $\Lambda$ 为诺特局部环，剩余域为 $k$。由（19.7.1）') + r"""
\src{222—223}
\subsection*{第四章提要及导言（节选）}
\begin{enumerate}[label=§\arabic*.,start=18]
""" + part(r'\item 平展态射的补充。亨泽尔局部环与严格局部环。',r'\end{enumerate}') + r"""
\end{enumerate}
""" + row(r'\noindent\textit{b)} 对以后各章最重要的概念') + '\n' + row(r'\noindent\textit{c)} 第1至10节可以看作预备材料')
