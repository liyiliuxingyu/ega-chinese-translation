"""平展预概形的分支及其在整闭包中的分解"""
from delta import apply
import re


def revise(book):
    return apply(book,'r461')


def reader(book):
    i=book.index(r'\egas{18.10.7}',book.index(r'\chapter{概形与概形态射的局部研究}'))
    body=book[i:book.index(r'\egap{18.10.10}',i)]
    assert body.count(r'\egas{')==3 and body.count(r'\egap{')==0
    assert body.count(r'\tag{')==0 and body.count(r'\begin{tikzcd}')==0
    body=re.sub(r'\\ega[ps]\{(18\.\d+\.[\d.]+)\}(?:\{[^{}]*\})?',lambda m:m[0]+r'\hypertarget{r461:'+m[1]+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:IV-18:(18\.10\.[7-9])\}',lambda m:r'\hyperlink{r461:'+m[1]+'}',body)
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-18}
\markboth{第四章第四分册}{平展预概形的分支及其在整闭包中的分解}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(161,162))+r"""}\par
\hypertarget{orig:IV4:161}{}
\providecommand{\shens}[1]{{}^{\mathrm{hs}}\!#1}
""" + body
