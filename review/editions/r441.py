"""穿孔局部谱的连通性与正则函数的延拓"""
from delta import apply
import re


def revise(book):
    return apply(book,'r441')


def reader(book):
    i=book.index(r'\egas{18.9.7.3}',book.index(r'\chapter{概形与概形态射的局部研究}'))
    body=book[i:book.index(r'\egas{18.9.7.7}',i)]
    assert body.count(r'\egas{')==3 and body.count(r'\egap{')==0
    assert body.count(r'\tag{')==1 and body.count(r'\begin{tikzcd}')==0
    body=re.sub(r'\\ega[ps]\{(18\.\d+\.[\d.]+)\}(?:\{[^{}]*\})?',lambda m:m[0]+r'\hypertarget{r441:'+m[1]+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:IV-18:(18\.9\.7\.[356])\}',lambda m:r'\hyperlink{r441:'+m[1]+'}',body)
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-18}
\markboth{第四章第四分册}{穿孔局部谱的连通性与正则函数的延拓}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(153,156))+r"""}\par
\hypertarget{orig:IV4:153}{}
\providecommand{\egah}[1]{{}^{\mathrm h}\!#1}
\providecommand{\egahs}[1]{{}^{\mathrm{hs}}\!#1}
\providecommand{\EgaHens}[1]{{}^{\mathrm h}\!#1}
\providecommand{\EgaLoc}{\operatorname{Hom.loc}}
\providecommand{\EgaSloc}{\operatorname{Hom.sloc}}
""" + body
