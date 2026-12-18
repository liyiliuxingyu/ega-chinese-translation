"""IV 16.7. Principal parts of a module."""
from delta import apply
import re


def revise(book):
    return apply(book,'r225')


def reader(book):
    i=book.index(r'\egap{16.7.1}')
    body=book[i:book.index(r'\subsection[微分算子]',i)]
    assert body.count(r'\egas{')==3 and body.count(r'\egap{')==7
    assert body.count(r'\tag{')==13 and body.count(r'\begin{tikzcd}')==1
    body=re.sub(r'\\ega[ps]\{(16\.7\.\d+)\}(?:\{[^{}]*\})?',lambda m:m[0]+r'\hypertarget{r225:'+m[1]+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:IV-16:(16\.7\.\d+)\}',lambda m:r'\hyperlink{r225:'+m[1]+'}',body)
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-16}
\markboth{第四章第四分册}{模的主部层}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(36,40))+r"""}\par
\hypertarget{orig:IV4:36}{}
\subsection*{16.7\quad 模的主部层}
""" + body
