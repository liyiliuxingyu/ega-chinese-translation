"""单支性和亨泽尔局部环的诺特逼近"""
from delta import apply
import re


def revise(book):
    return apply(book,'r405')


def reader(book):
    i=book.index(r'\egas{18.6.12}',book.index(r'\chapter{概形与概形态射的局部研究}'))
    body=book[i:book.index(r'% 同页续18.7。',i)]
    assert body.count(r'\egas{')==4 and body.count(r'\egap{')==0
    assert body.count(r'\tag{')==0 and body.count(r'\begin{tikzcd}')==0
    body=re.sub(r'\\ega[ps]\{(18\.\d+\.[\d.]+)\}(?:\{[^{}]*\})?',lambda m:m[0]+r'\hypertarget{r405:'+m[1]+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:IV-18:(18\.6\.(?:12|13|14|15))\}',lambda m:r'\hyperlink{r405:'+m[1]+'}',body)
    body=body.replace(r'（ii）设 $B=\varinjlim',r'\clearpage（ii）设 $B=\varinjlim')
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-18}
\markboth{第四章第四分册}{单支性和亨泽尔局部环的诺特逼近}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(141,143))+r"""}\par
\hypertarget{orig:IV4:141}{}
\providecommand{\EgaHens}[1]{{}^{\mathrm h}\!#1}
\providecommand{\EgaLoc}{\operatorname{Hom.loc}}
\providecommand{\EgaSloc}{\operatorname{Hom.sloc}}
""" + body
