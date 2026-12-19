"""横截正则浸入的性质与拟截面"""
from delta import apply
import re


def revise(book):
    return apply(book,'r549')


def reader(book):
    i=book.index(r'\egas{19.2.6}',book.index(r'\chapter{概形与概形态射的局部研究}'))
    body=book[i:book.index(r'\subsection{相对完全交（平坦情形）}',i)]
    assert body.count(r'\egas{')==4 and body.count(r'\egap{')==0
    assert body.count(r'\tag{')==0 and body.count(r'\begin{tikzcd}')==0
    body=re.sub(r'\\ega[ps]\{(19\.\d+\.[\d.]+)\}(?:\{[^{}]*\})?',lambda m:m[0]+r'\hypertarget{r549:'+m[1]+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:IV-19:(19\.2\.[6-9])\}',lambda m:r'\hyperlink{r549:'+m[1]+'}',body)
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-19}
\markboth{第四章第四分册}{横截正则浸入的性质与拟截面}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(192,194))+r"""}\par
\begingroup
""" + body
