"""List 3 A, with the two chapter 0 diagrams and selected passages for comparison."""
from delta import apply

def revise(book):
    return apply(book,'r29')

def reader(book):
    def between(start, stop, pos=0):
        i=book.index(start,pos)
        return book[i:book.index(stop,i)].rstrip()+'\n'
    start=book.index(r'\egap{18.1.3}')
    text=between('% BEGIN A.tex',r'\subsection*{B）正文的修改}')+r"""
\endgroup
\clearpage
\markboth{清单三 A}{正文对读}
\egasection{附录\quad 正文对读}
\noindent 本附录选录清单所涉各节中的若干段，便于对照图式、作者改文与译者校注。
"""
    for scope,num,title,first,last in [
        ('0-IV','18.1.3','第0章，第四章第一分册原印第52页',r'\egap{18.1.3}',r'\egap{18.1.4}'),
        ('0-IV','20.5.4','第0章，第四章第一分册原印第130页',r'\egap{20.5.4}',r'\egas{20.5.5}'),
        ('IV-6','6.15.2','第四章第二分册，方程与整闭包',r'\egap{6.15.2}',r'\egap{6.15.3}'),
        ('IV-7','7.5.4','第四章第二分册，注（7.5.4）第（iii）项',r'（iii）当性质 $R$ 满足',r'（iv）考虑性质 $R(C)$'),
        ('IV-13-15','14.5.11.1','第四章第三分册，截面与基变换',r'\egas{14.5.11.1}',r'此判据还有如下变形'),
        ('IV-13-15','15.6.10','第四章第三分册，注（15.6.10）',r'\egas{15.6.10}{注}',r'\subsection{附录：局部固有性的赋值判据}'),
    ]:
        key='new:'+scope+':'+num
        local='r29:'+num
        text=text.replace(r'\hyperlink{'+key+'}',r'\hyperlink{'+local+'}')
        text+=r'\renewcommand{\newscope}{'+scope+'}\n'
        text+=r'\Needspace{16\baselineskip}\hypertarget{'+local+r'}{}\subsection*{'+title+'}\n'
        text+=between(first,last,start)
    return text
