"""亨泽尔局部整环的泛形式纤维"""
from delta import apply
import re


def revise(book):
    return apply(book,'r473')


def reader(book):
    i=book.index(r'\egas{18.9.6}',book.index(r'\chapter{概形与概形态射的局部研究}'))
    i=book.index(r'\hypertarget{counter:IV:18.9.6:ii}',i)
    body=book[i:book.index(r'\par\noindent\textit{译者后记（iii 的后出结果）。}',i)]
    assert body.count(r'\egas{')==0 and body.count(r'\egap{')==0
    assert body.count(r'\tag{')==0 and body.count(r'\begin{tikzcd}')==0
    body=re.sub(r'\\ega[ps]\{(18\.\d+\.[\d.]+)\}(?:\{[^{}]*\})?',lambda m:m[0]+r'\hypertarget{r473:'+m[1]+'}{}',body)
    assert 'counter:IV:18.9.6:ii' in body
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-18}
\markboth{第四章第四分册}{亨泽尔局部整环的泛形式纤维}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(152,153))+r"""}\par
\hypertarget{orig:IV4:152}{}
\providecommand{\EgaHens}[1]{{}^{\mathrm h}\!#1}
\providecommand{\EgaLoc}{\operatorname{Hom.loc}}
\providecommand{\EgaSloc}{\operatorname{Hom.sloc}}
""" + body
