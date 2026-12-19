"""局部参数系的提升及有限换底"""
from delta import apply
import re


def revise(book):
    return apply(book,'r497')


def reader(book):
    i=book.index(r'\egas{18.11.3.3}',book.index(r'\chapter{概形与概形态射的局部研究}'))
    body=book[i:book.index(r'现记下这个引理。',i)]
    assert body.count(r'\egas{')==2 and body.count(r'\egap{')==0
    assert body.count(r'\tag{')==0 and body.count(r'\begin{tikzcd}')==0
    body=re.sub(r'\\ega[ps]\{(18\.\d+\.[\d.]+)\}(?:\{[^{}]*\})?',lambda m:m[0]+r'\hypertarget{r497:'+m[1]+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:IV-18:(18\.11\.3\.[34])\}',lambda m:r'\hyperlink{r497:'+m[1]+'}',body)
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-18}
\markboth{第四章第四分册}{局部参数系的提升及有限换底}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(171,174))+r"""}\par
\hypertarget{orig:IV4:171}{}

""" + body
