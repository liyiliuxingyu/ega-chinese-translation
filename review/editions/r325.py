"""一族横截态射与多重交的余法层"""
from delta import apply
import re


def revise(book):
    return apply(book,'r325')


def reader(book):
    i=book.index(r'\egap{17.13.9}')
    body=book[i:book.index(r'\subsection{光滑态射、非分歧态射与平展态射的局部刻画及无穷小刻画}',i)]
    assert body.count(r'\egas{')==2 and body.count(r'\egap{')==2
    assert body.count(r'\tag{')==6 and body.count(r'\begin{tikzcd}')==1
    body=re.sub(r'\\ega[ps]\{(17\.\d+\.[\d.]+)\}(?:\{[^{}]*\})?',lambda m:m[0]+r'\hypertarget{r325:'+m[1]+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:IV-17:(17\.13\.(?:9|1[0-2]))\}',lambda m:r'\hyperlink{r325:'+m[1]+'}',body)
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-17}
\markboth{第四章第四分册}{一族横截态射与多重交的余法层}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(95,99))+r"""}\par
\hypertarget{orig:IV4:95}{}
\begingroup
\newcommand{\trOm}[1]{\Omega^1_{#1/S}}
\newcommand{\trT}[1]{\trOm{#1}\otimes_{\OO_{#1}}\OO_T}
""" + body
