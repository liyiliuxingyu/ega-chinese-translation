"""相对完全交的判据与复合"""
from delta import apply
import re


def revise(book):
    return apply(book,'r557')


def reader(book):
    i=book.index(r'\egas{19.3.5}',book.index(r'\chapter{概形与概形态射的局部研究}'))
    body=book[i:book.index(r'\subsection{应用：爆破所得预概形的正则性与光滑性判据}',i)]
    assert body.count(r'\egas{')==6 and body.count(r'\egap{')==0
    assert body.count(r'\tag{')==0 and body.count(r'\begin{tikzcd}')==0
    body=re.sub(r'\\ega[ps]\{(19\.\d+\.[\d.]+)\}(?:\{[^{}]*\})?',lambda m:m[0]+r'\hypertarget{r557:'+m[1]+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:IV-19:(19\.3\.(?:[5-9]|10))\}',lambda m:r'\hyperlink{r557:'+m[1]+'}',body)
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-19}
\markboth{第四章第四分册}{相对完全交的判据与复合}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(195,198))+r"""}\par
\hypertarget{orig:IV4:195}{}

""" + body
