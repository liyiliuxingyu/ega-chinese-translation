"""纤维深度与闭集补上的上同调"""
from delta import apply
import re


def revise(book):
    return apply(book,'r605')


def reader(book):
    i=book.index(r'\egas{19.9.8}',book.index(r'\chapter{概形与概形态射的局部研究}'))
    body=book[i:book.index(r'% END section19-body.tex',i)]
    assert body.count(r'\egas{')==2 and body.count(r'\egap{')==0
    assert body.count(r'\tag{')==0 and body.count(r'\begin{tikzcd}')==0
    body=re.sub(r'\\ega[ps]\{(19\.\d+\.[\d.]+)\}(?:\{[^{}]*\})?',lambda m:m[0]+r'\hypertarget{r605:'+m[1]+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:IV-19:(19\.9\.[89])\}',lambda m:r'\hyperlink{r605:'+m[1]+'}',body)
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-19}
\markboth{第四章第四分册}{纤维深度与闭集补上的上同调}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(224,226))+r"""}\par
\hypertarget{orig:IV4:224}{}

""" + body
