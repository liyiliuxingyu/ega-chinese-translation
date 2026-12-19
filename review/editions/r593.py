"""广中判据的第二种情形及其推论"""
from delta import apply
import re


def revise(book):
    return apply(book,'r593')


def reader(book):
    i=book.index(r'\egap{19.7.1.18}',book.index(r'\chapter{概形与概形态射的局部研究}'))
    body=book[i:book.index(r'\subsection{过渡到射影极限的性质}',i)]
    assert body.count(r'\egas{')==4 and body.count(r'\egap{')==1
    assert body.count(r'\tag{')==7 and body.count(r'\begin{tikzcd}')==0
    body=re.sub(r'\\ega[ps]\{(19\.\d+\.[\d.]+)\}(?:\{[^{}]*\})?',lambda m:m[0]+r'\hypertarget{r593:'+m[1]+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:IV-19:(19\.7\.(?:1\.18|[2345]))\}',lambda m:r'\hyperlink{r593:'+m[1]+'}',body)
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-19}
\markboth{第四章第四分册}{广中判据的第二种情形及其推论}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(217,220))+r"""}\par
\hypertarget{orig:IV4:217}{}
\begingroup
\newcommand{\HdK}{\mathfrak K}
\newcommand{\HdJ}{\mathfrak J}
\newcommand{\HdL}{\mathfrak L}
\newcommand{\Hdgr}{\operatorname{gr}}
\newcommand{\HdG}[1]{\Hdgr^{\bullet}_{#1}}
\newcommand{\HdA}{\operatorname{Ass}}
\newcommand{\HdT}{T_1,\ldots,T_n}
""" + body
