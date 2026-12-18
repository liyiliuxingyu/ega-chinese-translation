"""微分光滑预概形上的微分算子"""
from delta import apply
import re


def revise(book):
    return apply(book,'r249')


def reader(book):
    i=book.index(r'\subsection{微分光滑的 \texorpdfstring')
    body=book[i:book.index(r'\subsection{特征零的情形',i)]
    assert body.count(r'\egas{')==2 and body.count(r'\egap{')==1
    assert body.count(r'\tag{')==10 and body.count(r'\begin{tikzcd}')==0
    body=re.sub(r'\\ega[ps]\{(16\.\d+\.[\d.]+)\}(?:\{[^{}]*\})?',lambda m:m[0]+r'\hypertarget{r249:'+m[1]+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:IV-16:(16\.11\.[1-3])\}',lambda m:r'\hyperlink{r249:'+m[1]+'}',body)
    macros=book[book.rindex(r'\begingroup',0,i):book.index(r'\egas{16.10.1}')]
    assert r'\newcommand{\egaiGr}' in macros
    body=macros+body.replace(r'\subsection{微分光滑的 \texorpdfstring{$S$}{S}-预概形上的微分算子}\label{toc:iv4:13}',r'\subsection*{16.11\quad 微分光滑的 $S$-预概形上的微分算子}')
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-16}
\markboth{第四章第四分册}{微分光滑预概形上的微分算子}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(53,56))+r"""}\par
\hypertarget{orig:IV4:53}{}

""" + body
