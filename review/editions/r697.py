"""EGA IV, mathematical verification and editorial notes."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r697')


def reader(book):
    pieces=[]
    for k in ["r697-69831"]:
        i=book.index('% begin '+k+'\n')
        pieces.append(book[i:book.index('% end '+k,i)].rstrip())
    body='\n'.join(pieces)
    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r697:row:'+(m[1] or m[2])+'}{}',body)
    body=body
    start=book.index(r'\egas{19.7.1}{定理（广中）}')
    body=book[start:book.index('% end r697-69831',start)]
    body=body.replace(r'\hyperlink{new:IV-19:19.7.1}{19.7.1}', r'\hyperlink{r697:statement}{19.7.1}')
    body=r'\hypertarget{r697:statement}{}'+body
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-19}
\markboth{第四章第四分册}{广中判据中理想分离性的底环}
\widowpenalty=10000\clubpenalty=10000
\interfootnotelinepenalty=10000
\begingroup
\newcommand{\HdK}{\mathfrak K}
\newcommand{\HdJ}{\mathfrak J}
\newcommand{\HdL}{\mathfrak L}
\newcommand{\Hdgr}{\operatorname{gr}}
\newcommand{\HdG}[1]{\Hdgr^{\bullet}_{#1}}
\newcommand{\HdA}{\operatorname{Ass}}
\newcommand{\HdT}{T_1,\ldots,T_n}
""" + body + r"""
\endgroup
"""
