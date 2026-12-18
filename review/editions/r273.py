"""非分歧态射的局部判据与重合预概形"""
from delta import apply
import re


def revise(book):
    return apply(book,'r273')


def reader(book):
    i=book.index(r'\egas{17.4.4}')
    body=book[i:book.index(r'\subsection{光滑态射的刻画}',i)]
    assert body.count(r'\egas{')==6 and body.count(r'\egap{')==1
    assert body.count(r'\tag{')==0 and body.count(r'\begin{tikzcd}')==0
    body=re.sub(r'\\ega[ps]\{(17\.\d+\.[\d.]+)\}(?:\{[^{}]*\})?',lambda m:m[0]+r'\hypertarget{r273:'+m[1]+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:IV-17:(17\.4\.(?:[4-9]|10))\}',lambda m:r'\hyperlink{r273:'+m[1]+'}',body)
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-17}
\markboth{第四章第四分册}{非分歧态射的局部判据与重合预概形}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(65,68))+r"""}\par
\hypertarget{orig:IV4:65}{}

""" + body
