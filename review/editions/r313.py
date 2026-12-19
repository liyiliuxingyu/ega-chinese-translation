"""光滑预概形的光滑子预概形。光滑态射与微分光滑态射"""
from delta import apply
import re


def revise(book):
    return apply(book,'r313')


def reader(book):
    i=book.index(r'\subsection{光滑预概形的光滑子预概形。光滑态射与微分光滑态射}')
    body=book[i:book.index(r'\subsection{横截态射}',i)]
    assert body.count(r'\egas{')==8 and body.count(r'\egap{')==0
    assert body.count(r'\tag{')==0 and body.count(r'\begin{tikzcd}')==1
    body=re.sub(r'\\ega[ps]\{(17\.\d+\.[\d.]+)\}(?:\{[^{}]*\})?',lambda m:m[0]+r'\hypertarget{r313:'+m[1]+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:IV-17:(17\.12\.[1-8])\}',lambda m:r'\hyperlink{r313:'+m[1]+'}',body)
    body=body.replace(r'\subsection{光滑预概形的光滑子预概形。光滑态射与微分光滑态射}\label{toc:iv4:27}',r'\subsection*{17.12\quad 光滑预概形的光滑子预概形。光滑态射与微分光滑态射}')
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-17}
\markboth{第四章第四分册}{光滑预概形的光滑子预概形。光滑态射与微分光滑态射}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(85,90))+r"""}\par
\hypertarget{orig:IV4:85}{}

""" + body
