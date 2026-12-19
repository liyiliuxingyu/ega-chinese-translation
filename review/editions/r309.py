"""光滑预概形之间的光滑态射"""
from delta import apply
import re


def revise(book):
    return apply(book,'r309')


def reader(book):
    i=book.index(r'\subsection{光滑预概形之间的光滑态射}')
    body=book[i:book.index(r'\subsection{光滑预概形的光滑子预概形。光滑态射与微分光滑态射}',i)]
    assert body.count(r'\egas{')==5 and body.count(r'\egap{')==0
    assert body.count(r'\tag{')==2 and body.count(r'\begin{tikzcd}')==0
    body=re.sub(r'\\ega[ps]\{(17\.\d+\.[\d.]+)\}(?:\{[^{}]*\})?',lambda m:m[0]+r'\hypertarget{r309:'+m[1]+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:IV-17:(17\.11\.[1-5])\}',lambda m:r'\hyperlink{r309:'+m[1]+'}',body)
    body=body.replace(r'\subsection{光滑预概形之间的光滑态射}\label{toc:iv4:26}',r'\subsection*{17.11\quad 光滑预概形之间的光滑态射}')
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-17}
\markboth{第四章第四分册}{光滑预概形之间的光滑态射}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(82,86))+r"""}\par
\hypertarget{orig:IV4:82}{}

""" + body
