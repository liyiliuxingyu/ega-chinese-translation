"""光滑性、等维性与局部环"""
from delta import apply
import re


def revise(book):
    return apply(book,'r281')


def reader(book):
    i=book.index(r'\egas{17.5.5}')
    body=book[i:book.index(r'\subsection{平展态射的刻画}',i)]
    assert body.count(r'\egas{')==4 and body.count(r'\egap{')==0
    assert body.count(r'\tag{')==0 and body.count(r'\begin{tikzcd}')==0
    body=re.sub(r'\\ega[ps]\{(17\.\d+\.[\d.]+)\}(?:\{[^{}]*\})?',lambda m:m[0]+r'\hypertarget{r281:'+m[1]+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:IV-17:(17\.5\.[5-8])\}',lambda m:r'\hyperlink{r281:'+m[1]+'}',body)
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-17}
\markboth{第四章第四分册}{光滑性、等维性与局部环}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(69,71))+r"""}\par
\hypertarget{orig:IV4:69}{}

""" + body
