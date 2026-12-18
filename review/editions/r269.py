"""非分歧态射的刻画"""
from delta import apply
import re


def revise(book):
    return apply(book,'r269')


def reader(book):
    i=book.index(r'\subsection{非分歧态射的刻画}')
    body=book[i:book.index(r'\egas{17.4.4}',i)]
    assert body.count(r'\egas{')==4 and body.count(r'\egap{')==0
    assert body.count(r'\tag{')==1 and body.count(r'\begin{tikzcd}')==1
    body=re.sub(r'\\ega[ps]\{(17\.\d+\.[\d.]+)\}(?:\{[^{}]*\})?',lambda m:m[0]+r'\hypertarget{r269:'+m[1]+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:IV-17:(17\.4\.(?:1\.2|[1-3]))\}',lambda m:r'\hyperlink{r269:'+m[1]+'}',body)
    body=body.replace(r'\subsection{非分歧态射的刻画}\label{toc:iv4:19}',r'\subsection*{17.4\quad 非分歧态射的刻画}')
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-17}
\markboth{第四章第四分册}{非分歧态射的刻画}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(63,66))+r"""}\par
\hypertarget{orig:IV4:63}{}

""" + body
