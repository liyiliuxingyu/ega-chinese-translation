"""IV 16.5.14–18. Local lifts and torsors."""
from delta import apply
import re


def revise(book):
    return apply(book,'r217')


def reader(book):
    i=book.index(r'\egap{16.5.14}')
    body=book[i:book.index(r'\endgroup',i)]
    assert body.count(r'\egas{')==3 and body.count(r'\egap{')==2
    assert body.count(r'\tag{')==3 and body.count(r'\begin{tikzcd}')==2
    body=re.sub(r'\\ega[ps]\{(16\.5\.\d+)\}(?:\{[^{}]*\})?',lambda m:m[0]+r'\hypertarget{r217:'+m[1]+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:IV-16:(16\.5\.1[4-8])\}',lambda m:r'\hyperlink{r217:'+m[1]+'}',body)
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-16}
\markboth{第四章第四分册}{平方零提升与扭子}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(31,35))+r"""}\par
\hypertarget{orig:IV4:31}{}
\subsection*{16.5\quad 相对切层与切丛。导子（续）}
""" + body
