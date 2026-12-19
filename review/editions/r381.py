"""亨泽尔对与截面的延拓"""
from delta import apply
import re


def revise(book):
    return apply(book,'r381')


def reader(book):
    i=book.index(r'\egas{18.5.4}',book.index(r'\chapter{概形与概形态射的局部研究}'))
    body=book[i:book.index(r'\egas{18.5.11}',i)]
    assert body.count(r'\egas{')==9 and body.count(r'\egap{')==0
    assert body.count(r'\tag{')==2 and body.count(r'\begin{tikzcd}')==1
    body=re.sub(r'\\ega[ps]\{(18\.\d+\.[\d.]+)\}(?:\{[^{}]*\})?',lambda m:m[0]+r'\hypertarget{r381:'+m[1]+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:IV-18:(18\.5\.(?:4(?:\.3|\.4)?|5|6|7|8|9|10))\}',lambda m:r'\hyperlink{r381:'+m[1]+'}',body)
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-18}
\markboth{第四章第四分册}{亨泽尔对与截面的延拓}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(127,131))+r"""}\par
\hypertarget{orig:IV4:127}{}

""" + body
