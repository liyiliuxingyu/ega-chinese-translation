"""微分光滑态射"""
from delta import apply
import re


def revise(book):
    return apply(book,'r245')


def reader(book):
    i=book.index(r'\subsection{微分光滑态射}')
    body=book[i:book.index(r'\subsection{微分光滑的 \texorpdfstring',i)]
    assert body.count(r'\egas{')==6 and body.count(r'\egap{')==0
    assert body.count(r'\tag{')==0 and body.count(r'\begin{tikzcd}')==0
    body=re.sub(r'\\ega[ps]\{(16\.\d+\.[\d.]+)\}(?:\{[^{}]*\})?',lambda m:m[0]+r'\hypertarget{r245:'+m[1]+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:IV-16:(16\.10\.[1-6])\}',lambda m:r'\hyperlink{r245:'+m[1]+'}',body)
    body=body.replace(r'\subsection{微分光滑态射}\label{toc:iv4:12}',r'\subsection*{16.10\quad 微分光滑态射}')
    body=body.rstrip().removesuffix(r'\Needspace{6\baselineskip}')+r'\endgroup'
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-16}
\markboth{第四章第四分册}{微分光滑态射}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(51,54))+r"""}\par
\hypertarget{orig:IV4:51}{}

""" + body
