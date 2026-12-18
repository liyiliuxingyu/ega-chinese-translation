"""IV 16.8.1–8. Differential operators and continuity."""
from delta import apply
import re


def revise(book):
    return apply(book,'r229')


def reader(book):
    i=book.index(r'\subsection[微分算子]')
    body=book[i:book.index(r'\egas{16.8.9}',i)]
    assert body.count(r'\egas{')==4 and body.count(r'\egap{')==4
    assert body.count(r'\tag{')==7 and body.count(r'\begin{tikzcd}')==1
    body=body.replace(r'\subsection[微分算子]{微分算子',r'\subsection*{16.8\quad 微分算子').replace(r'\label{toc:iv4:10}','')
    body=re.sub(r'\\ega[ps]\{(16\.8\.\d+)\}(?:\{[^{}]*\})?',lambda m:m[0]+r'\hypertarget{r229:'+m[1]+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:IV-16:(16\.8\.[1-8])\}',lambda m:r'\hyperlink{r229:'+m[1]+'}',body)
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-16}
\markboth{第四章第四分册}{微分算子}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(39,44))+r"""}\par
\hypertarget{orig:IV4:39}{}
""" + body
