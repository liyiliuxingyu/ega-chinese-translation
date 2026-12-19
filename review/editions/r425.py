"""严格亨泽尔化、几何单支性与滤过归纳极限"""
from delta import apply
import re


def revise(book):
    return apply(book,'r425')


def reader(book):
    i=book.index(r'\egas{18.8.12}',book.index(r'\chapter{概形与概形态射的局部研究}'))
    body=book[i:book.index(r'\subsection{诺特亨泽尔环的形式纤维}',i)]
    assert body.count(r'\egas{')==7 and body.count(r'\egap{')==0
    assert body.count(r'\tag{')==0 and body.count(r'\begin{tikzcd}')==0
    body=re.sub(r'\\ega[ps]\{(18\.\d+\.[\d.]+)\}(?:\{[^{}]*\})?',lambda m:m[0]+r'\hypertarget{r425:'+m[1]+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:IV-18:(18\.8\.1[2-8])\}',lambda m:r'\hyperlink{r425:'+m[1]+'}',body)
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-18}
\markboth{第四章第四分册}{严格亨泽尔化、几何单支性与滤过归纳极限}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(149,151))+r"""}\par
\hypertarget{orig:IV4:149}{}
\providecommand{\egah}[1]{{}^{\mathrm h}\!#1}
\providecommand{\egahs}[1]{{}^{\mathrm{hs}}\!#1}
\providecommand{\EgaHens}[1]{{}^{\mathrm h}\!#1}
\providecommand{\EgaLoc}{\operatorname{Hom.loc}}
\providecommand{\EgaSloc}{\operatorname{Hom.sloc}}
""" + body
