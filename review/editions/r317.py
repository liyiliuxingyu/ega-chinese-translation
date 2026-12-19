"""横截态射"""
from delta import apply
import re


def revise(book):
    return apply(book,'r317')


def reader(book):
    i=book.index(r'\subsection{横截态射}')
    body=book[i:book.index(r'\egap{17.13.5}',i)]
    assert body.count(r'\egas{')==3 and body.count(r'\egap{')==1
    assert body.count(r'\tag{')==5 and body.count(r'\begin{tikzcd}')==2
    body=re.sub(r'\\ega[ps]\{(17\.\d+\.[\d.]+)\}(?:\{[^{}]*\})?',lambda m:m[0]+r'\hypertarget{r317:'+m[1]+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:IV-17:(17\.13\.[1-4])\}',lambda m:r'\hyperlink{r317:'+m[1]+'}',body)
    body=body.replace(r'\subsection{横截态射}\label{toc:iv4:28}',r'\subsection*{17.13\quad 横截态射}')
    for key in ['17.13.2','17.13.4']:
        body=body.replace(r'\egas{'+key+'}',r'\clearpage\egas{'+key+'}')
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-17}
\markboth{第四章第四分册}{横截态射}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(89,93))+r"""}\par
\hypertarget{orig:IV4:89}{}

""" + body + r"\endgroup"
