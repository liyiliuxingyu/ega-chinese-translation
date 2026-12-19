"""谢瓦莱定理与形式非分歧态射的局部分解"""
from delta import apply
import re


def revise(book):
    return apply(book,'r365')


def reader(book):
    i=book.index(r'\egas{18.4.6}')
    body=book[i:book.index(r'\egas{18.4.8}',i)]
    assert body.count(r'\egas{')==3 and body.count(r'\egap{')==0
    assert body.count(r'\tag{')==0 and body.count(r'\begin{tikzcd}')==1
    body=re.sub(r'\\ega[ps]\{(18\.\d+\.[\d.]+)\}(?:\{[^{}]*\})?',lambda m:m[0]+r'\hypertarget{r365:'+m[1]+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:IV-18:(18\.4\.(?:6(?:\.1)?|7))\}',lambda m:r'\hyperlink{r365:'+m[1]+'}',body)
    body=body.replace(r'\egas{18.4.7}',r'\clearpage\egas{18.4.7}')
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-18}
\markboth{第四章第四分册}{谢瓦莱定理与形式非分歧态射的局部分解}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(120,123))+r"""}\par
\hypertarget{orig:IV4:120}{}

""" + body
