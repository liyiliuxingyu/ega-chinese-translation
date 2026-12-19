"""应用：爆破所得预概形的正则性与光滑性判据"""
from delta import apply
import re


def revise(book):
    return apply(book,'r561')


def reader(book):
    i=book.index(r'\subsection{应用：爆破所得预概形的正则性与光滑性判据}',book.index(r'\chapter{概形与概形态射的局部研究}'))
    body=book[i:book.index(r'\egas{19.4.6}',i)]
    assert body.count(r'\egas{')==4 and body.count(r'\egap{')==1
    assert body.count(r'\tag{')==1 and body.count(r'\begin{tikzcd}')==0
    body=re.sub(r'\\ega[ps]\{(19\.\d+\.[\d.]+)\}(?:\{[^{}]*\})?',lambda m:m[0]+r'\hypertarget{r561:'+m[1]+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:IV-19:(19\.4\.[1-5])\}',lambda m:r'\hyperlink{r561:'+m[1]+'}',body)
    body=body.replace(r'\subsection{应用：爆破所得预概形的正则性与光滑性判据}\label{toc:iv4:49}',r'\subsection*{19.4\quad 应用：爆破所得预概形的正则性与光滑性判据}')
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-19}
\markboth{第四章第四分册}{应用：爆破所得预概形的正则性与光滑性判据}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(198,200))+r"""}\par

""" + body
