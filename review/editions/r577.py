"""滤过模的正则性与德利涅的证明"""
from delta import apply
import re


def revise(book):
    return apply(book,'r577')


def reader(book):
    i=book.index(r'\egap{19.5.4}',book.index(r'\chapter{概形与概形态射的局部研究}'))
    body=book[i:book.index(r'\subsection{相对于滤过商模的正则序列}',i)]
    assert body.count(r'\egas{')==2 and body.count(r'\egap{')==5
    assert body.count(r'\tag{')==1 and body.count(r'\begin{tikzcd}')==0
    body=re.sub(r'\\ega[ps]\{(19\.\d+\.[\d.]+)\}(?:\{[^{}]*\})?',lambda m:m[0]+r'\hypertarget{r577:'+m[1]+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:IV-19:(19\.5\.(?:4|5(?:\.[1-4])?|6))\}',lambda m:r'\hyperlink{r577:'+m[1]+'}',body)
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-19}
\markboth{第四章第四分册}{滤过模的正则性与德利涅的证明}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(206,210))+r"""}\par
\hypertarget{orig:IV4:206}{}

""" + body
