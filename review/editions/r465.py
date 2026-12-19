"""非分歧代数的反等价、传递性与平移"""
from delta import apply
import re


def revise(book):
    return apply(book,'r465')


def reader(book):
    i=book.index(r'\egap{18.10.10}',book.index(r'\chapter{概形与概形态射的局部研究}'))
    body=book[i:book.index(r'\egas{18.10.16}',i)]
    assert body.count(r'\egas{')==4 and body.count(r'\egap{')==2
    assert body.count(r'\tag{')==0 and body.count(r'\begin{tikzcd}')==0
    body=re.sub(r'\\ega[ps]\{(18\.\d+\.[\d.]+)\}(?:\{[^{}]*\})?',lambda m:m[0]+r'\hypertarget{r465:'+m[1]+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:IV-18:(18\.10\.1[0-5])\}',lambda m:r'\hyperlink{r465:'+m[1]+'}',body)
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-18}
\markboth{第四章第四分册}{非分歧代数的反等价、传递性与平移}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(161,164))+r"""}\par
\hypertarget{orig:IV4:161}{}
\providecommand{\shens}[1]{{}^{\mathrm{hs}}\!#1}
""" + body
