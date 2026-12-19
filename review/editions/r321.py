"""一对横截态射与横截相交"""
from delta import apply
import re


def revise(book):
    return apply(book,'r321')


def reader(book):
    i=book.index(r'\egap{17.13.5}')
    body=book[i:book.index(r'\egap{17.13.9}',i)]
    assert body.count(r'\egas{')==2 and body.count(r'\egap{')==2
    assert body.count(r'\tag{')==8 and body.count(r'\begin{tikzcd}')==3
    body=re.sub(r'\\ega[ps]\{(17\.\d+\.[\d.]+)\}(?:\{[^{}]*\})?',lambda m:m[0]+r'\hypertarget{r321:'+m[1]+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:IV-17:(17\.13\.[5-8])\}',lambda m:r'\hyperlink{r321:'+m[1]+'}',body)
    for note in [r'\egas{17.13.8}',r'\textit{译者补图。}']:
        body=body.replace(note,r'\clearpage\noindent '+note)
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-17}
\markboth{第四章第四分册}{一对横截态射与横截相交}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(92,96))+r"""}\par
\hypertarget{orig:IV4:92}{}
\begingroup
\newcommand{\trOm}[1]{\Omega^1_{#1/S}}
\newcommand{\trT}[1]{\trOm{#1}\otimes_{\OO_{#1}}\OO_T}
""" + body + r"\endgroup"
