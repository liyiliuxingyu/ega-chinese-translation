"""平展换底与平坦性"""
from delta import apply
import re


def revise(book):
    return apply(book,'r369')


def reader(book):
    i=book.index(r'\egas{18.4.8}')
    body=book[i:book.index(r'\egas{18.4.14}',i)]
    assert body.count(r'\egas{')==6 and body.count(r'\egap{')==0
    assert body.count(r'\tag{')==0 and body.count(r'\begin{tikzcd}')==1
    body=re.sub(r'\\ega[ps]\{(18\.\d+\.[\d.]+)\}(?:\{[^{}]*\})?',lambda m:m[0]+r'\hypertarget{r369:'+m[1]+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:IV-18:(18\.4\.(?:8|9|10|11|12|13))\}',lambda m:r'\hyperlink{r369:'+m[1]+'}',body)
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-18}
\markboth{第四章第四分册}{平展换底与平坦性}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(122,125))+r"""}\par
\hypertarget{orig:IV4:122}{}

""" + body
