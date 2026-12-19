"""亨泽尔化的泛性质与整扩张"""
from delta import apply
import re


def revise(book):
    return apply(book,'r397')


def reader(book):
    i=book.index(r'\egas{18.6.6}',book.index(r'\chapter{概形与概形态射的局部研究}'))
    body=book[i:book.index(r'\egas{18.6.9}',i)]
    assert body.count(r'\egas{')==2 and body.count(r'\egap{')==1
    assert body.count(r'\tag{')==0 and body.count(r'\begin{tikzcd}')==0
    body=re.sub(r'\\ega[ps]\{(18\.\d+\.[\d.]+)\}(?:\{[^{}]*\})?',lambda m:m[0]+r'\hypertarget{r397:'+m[1]+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:IV-18:(18\.6\.(?:6|7|8))\}',lambda m:r'\hyperlink{r397:'+m[1]+'}',body)
    body=body.replace(r'\egap{18.6.7}',r'\clearpage\egap{18.6.7}').replace(r'\egas{18.6.8}',r'\clearpage\egas{18.6.8}')
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-18}
\markboth{第四章第四分册}{亨泽尔化的泛性质与整扩张}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(137,140))+r"""}\par
\hypertarget{orig:IV4:137}{}
\providecommand{\EgaHens}[1]{{}^{\mathrm h}\!#1}
\providecommand{\EgaLoc}{\operatorname{Hom.loc}}
\providecommand{\EgaSloc}{\operatorname{Hom.sloc}}
""" + body
