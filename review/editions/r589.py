"""广中判据的三重归纳与第一种情形"""
from delta import apply
import re


def revise(book):
    return apply(book,'r589')


def reader(book):
    i=book.index(r'\egap{19.7.1.5}',book.index(r'\chapter{概形与概形态射的局部研究}'))
    body=book[i:book.index(r'\egap{19.7.1.18}',i)]
    assert body.count(r'\egas{')==1 and body.count(r'\egap{')==2
    assert body.count(r'\tag{')==13 and body.count(r'\begin{tikzcd}')==0
    body=re.sub(r'\\ega[ps]\{(19\.\d+\.[\d.]+)\}(?:\{[^{}]*\})?',lambda m:m[0]+r'\hypertarget{r589:'+m[1]+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:IV-19:(19\.7\.1\.(?:5|7|8))\}',lambda m:r'\hyperlink{r589:'+m[1]+'}',body)
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-19}
\markboth{第四章第四分册}{广中判据的三重归纳与第一种情形}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(214,218))+r"""}\par
\hypertarget{orig:IV4:214}{}
\begingroup
\newcommand{\HdK}{\mathfrak K}
\newcommand{\HdJ}{\mathfrak J}
\newcommand{\HdL}{\mathfrak L}
\newcommand{\Hdgr}{\operatorname{gr}}
\newcommand{\HdG}[1]{\Hdgr^{\bullet}_{#1}}
\newcommand{\HdA}{\operatorname{Ass}}
\newcommand{\HdT}{T_1,\ldots,T_n}
""" + body + "\n\\endgroup\n"
