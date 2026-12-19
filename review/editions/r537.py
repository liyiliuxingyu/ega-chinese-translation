"""正则浸入的换底与复合"""
from delta import apply
import re


def revise(book):
    return apply(book,'r537')


def reader(book):
    i=book.index(r'\egas{19.1.5}',book.index(r'\chapter{概形与概形态射的局部研究}'))
    body=book[i:book.index(r'\egas{19.1.6}',i)]
    assert body.count(r'\egas{')==1 and body.count(r'\egap{')==0
    assert body.count(r'\tag{')==1 and body.count(r'\begin{tikzcd}')==0
    body=re.sub(r'\\ega[ps]\{(19\.\d+\.[\d.]+)\}(?:\{[^{}]*\})?',lambda m:m[0]+r'\hypertarget{r537:'+m[1]+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:IV-19:(19\.1\.5)\}',lambda m:r'\hyperlink{r537:'+m[1]+'}',body)
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-19}
\markboth{第四章第四分册}{正则浸入的换底与复合}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(186,189))+r"""}\par
\hypertarget{orig:IV4:186}{}
\providecommand{\idealK}{\mathfrak K}
\providecommand{\sheafK}{\mathscr K}
""" + body
