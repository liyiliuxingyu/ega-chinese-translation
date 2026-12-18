"""微分算子的复合与直和"""
from delta import apply
import re


def revise(book):
    return apply(book,'r233')


def reader(book):
    i=book.index(r'\egas{16.8.9}')
    body=book[i:book.index(r'\subsection{正则浸入与拟正则浸入}',i)]
    assert body.count(r'\egas{')==4 and body.count(r'\egap{')==0
    assert body.count(r'\tag{')==3 and body.count(r'\begin{tikzcd}')==3
    body=re.sub(r'\\ega[ps]\{(16\.\d+\.[\d.]+)\}(?:\{[^{}]*\})?',lambda m:m[0]+r'\hypertarget{r233:'+m[1]+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:IV-16:(16\.8\.(?:9(?:\.1)?|10|11))\}',lambda m:r'\hyperlink{r233:'+m[1]+'}',body)
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-16}
\markboth{第四章第四分册}{微分算子的复合与直和}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(43,47))+r"""}\par
\hypertarget{orig:IV4:43}{}
\providecommand{\EgaOpDiff}{\operatorname{Diff}}
\providecommand{\EgaShDiff}{\mathscr{D}\!iff}
\subsection*{16.8\quad 微分算子（续）}
""" + body
