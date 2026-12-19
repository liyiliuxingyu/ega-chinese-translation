"""亨泽尔判据与截面提升"""
from delta import apply
import re


def revise(book):
    return apply(book,'r385')


def reader(book):
    i=book.index(r'\egas{18.5.11}')
    body=book[i:book.index(r'\egas{18.5.13}',i)]
    assert body.count(r'\egas{')==2 and body.count(r'\egap{')==0
    assert body.count(r'\tag{')==0 and body.count(r'\begin{tikzcd}')==1
    body=re.sub(r'\\ega[ps]\{(18\.\d+\.[\d.]+)\}(?:\{[^{}]*\})?',lambda m:m[0]+r'\hypertarget{r385:'+m[1]+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:IV-18:(18\.5\.(?:11|12))\}',lambda m:r'\hyperlink{r385:'+m[1]+'}',body)
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-18}
\markboth{第四章第四分册}{亨泽尔判据与截面提升}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(130,133))+r"""}\par
\hypertarget{orig:IV4:130}{}

""" + body
