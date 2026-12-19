"""纤维孤立点的可分次数与有限平展判据"""
from delta import apply
import re


def revise(book):
    return apply(book,'r469')


def reader(book):
    i=book.index(r'\egas{18.10.16}',book.index(r'\chapter{概形与概形态射的局部研究}'))
    body=book[i:book.index(r'\egas{18.10.17}',i)]
    assert body.count(r'\egas{')==1 and body.count(r'\egap{')==0
    assert body.count(r'\tag{')==0 and body.count(r'\begin{tikzcd}')==0
    body=re.sub(r'\\ega[ps]\{(18\.\d+\.[\d.]+)\}(?:\{[^{}]*\})?',lambda m:m[0]+r'\hypertarget{r469:'+m[1]+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:IV-18:(18\.10\.16)\}',lambda m:r'\hyperlink{r469:'+m[1]+'}',body)
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-18}
\markboth{第四章第四分册}{纤维孤立点的可分次数与有限平展判据}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(163,166))+r"""}\par
\hypertarget{orig:IV4:163}{}
\providecommand{\shens}[1]{{}^{\mathrm{hs}}\!#1}
""" + body
