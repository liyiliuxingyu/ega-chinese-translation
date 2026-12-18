"""光滑态射的刻画"""
from delta import apply
import re


def revise(book):
    return apply(book,'r277')


def reader(book):
    i=book.index(r'\subsection{光滑态射的刻画}')
    body=book[i:book.index(r'\egas{17.5.5}',i)]
    assert body.count(r'\egas{')==4 and body.count(r'\egap{')==0
    assert body.count(r'\tag{')==2 and body.count(r'\begin{tikzcd}')==0
    body=re.sub(r'\\ega[ps]\{(17\.\d+\.[\d.]+)\}(?:\{[^{}]*\})?',lambda m:m[0]+r'\hypertarget{r277:'+m[1]+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:IV-17:(17\.5\.[1-4])\}',lambda m:r'\hyperlink{r277:'+m[1]+'}',body)
    body=body.replace(r'\subsection{光滑态射的刻画}\label{toc:iv4:20}',r'\subsection*{17.5\quad 光滑态射的刻画}')
    body=body.replace(r'\noindent\textit{译者补证（所取的拓扑）。}',r'\clearpage\noindent\textit{译者补证（所取的拓扑）。}')
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-17}
\markboth{第四章第四分册}{光滑态射的刻画}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(67,70))+r"""}\par
\hypertarget{orig:IV4:67}{}

""" + body
