"""第四章第四分册的原页、式号及条号分界。"""
import re
from delta import apply

def revise(book):
    return apply(book, 'r882')

def reader(book):
    a = book.index('% BEGIN section16-body.tex')
    v = book[a:book.index('% END B45.tex', a)]
    def span(start,end):
        a=v.index(start)
        return v[a:v.index(end,a)]
    def heading(n):
        return next(line for line in v.splitlines() if r'\label{toc:iv4:'+str(n)+'}' in line)
    body=r"""\let\cleardoublepage\clearpage
\raggedbottom
\widowpenalty=10000\clubpenalty=10000
\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-18}
\setcounter{section}{18}\setcounter{subsection}{1}
\markboth{第四章第四分册}{原页分界校样}
\noindent\textbf{第四章第四分册原页分界校样}\par
\noindent 本次节录涉及页界、条号与式号的若干段落。卷末附录保留整段，以核对原页和清单内的接续。\par
"""
    body+=span(heading(34),r'\egas{18.2.3}')
    body+=r'\setcounter{subsection}{3}'+'\n'+span(heading(36),r'\egas{18.4.2}')
    body+=r'\par\bigskip'+'\n'+span(r'\egas{18.10.3.1}',r'\egas{18.10.4}')
    body+=r'\par\bigskip'+'\n'+span(r'\egas{18.11.8}',r'\egas{18.11.9}')
    body+=r'\par\Needspace{11\baselineskip}\renewcommand{\newscope}{IV-19}\setcounter{section}{19}\setcounter{subsection}{8}'+'\n'
    body+=span(heading(54),r'\egas{19.9.2}')
    body+=r'\renewcommand{\newscope}{IV-21}\setcounter{section}{21}\setcounter{subsection}{2}'+'\n'
    body+=span(heading(66),r'\egas{21.4.8}')
    body+=r'\par\bigskip'+'\n'+span(r'\egap{21.6.5}',r'\egap{21.6.7}')
    body+=v[v.index('% BEGIN section21-backmatter-contents-body.tex'):]+r'\endgroup'
    return body
