"""严格局部环与严格亨泽尔化"""
from delta import apply
import re


def revise(book):
    return apply(book,'r413')


def reader(book):
    i=book.index(r'\subsection{严格局部环与严格亨泽尔化}')
    body=book[i:book.index(r'\egas{18.8.8}',i)]
    assert body.count(r'\egas{')==6 and body.count(r'\egap{')==1
    assert body.count(r'\tag{')==2 and body.count(r'\begin{tikzcd}')==0
    body=re.sub(r'\\ega[ps]\{(18\.\d+\.[\d.]+)\}(?:\{[^{}]*\})?',lambda m:m[0]+r'\hypertarget{r413:'+m[1]+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:IV-18:(18\.8\.[1-7])\}',lambda m:r'\hyperlink{r413:'+m[1]+'}',body)
    body=body.replace(r'\subsection{严格局部环与严格亨泽尔化}\label{toc:iv4:40}',r'\subsection*{18.8\quad 严格局部环与严格亨泽尔化}')
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-18}
\markboth{第四章第四分册}{严格局部环与严格亨泽尔化}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(144,147))+r"""}\par
\hypertarget{orig:IV4:144}{}
\providecommand{\egah}[1]{{}^{\mathrm h}\!#1}
\providecommand{\egahs}[1]{{}^{\mathrm{hs}}\!#1}
\providecommand{\EgaHens}[1]{{}^{\mathrm h}\!#1}
\providecommand{\EgaLoc}{\operatorname{Hom.loc}}
\providecommand{\EgaSloc}{\operatorname{Hom.sloc}}
""" + body
