"""对域上完备诺特局部代数的应用"""
from delta import apply
import re


def revise(book):
    return apply(book,'r489')


def reader(book):
    i=book.index(r'\subsection{对域上完备诺特局部代数的应用}',book.index(r'\chapter{概形与概形态射的局部研究}'))
    body=book[i:book.index(r'\egas{18.11.3}',i)]
    assert body.count(r'\egas{')==2 and body.count(r'\egap{')==0
    assert body.count(r'\tag{')==2 and body.count(r'\begin{tikzcd}')==0
    body=re.sub(r'\\ega[ps]\{(18\.\d+\.[\d.]+)\}(?:\{[^{}]*\})?',lambda m:m[0]+r'\hypertarget{r489:'+m[1]+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:IV-18:(18\.11\.[12])\}',lambda m:r'\hyperlink{r489:'+m[1]+'}',body)
    body=body.replace(r'\subsection{对域上完备诺特局部代数的应用}\label{toc:iv4:43}',r'\subsection*{18.11\quad 对域上完备诺特局部代数的应用}')
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-18}
\markboth{第四章第四分册}{对域上完备诺特局部代数的应用}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(169,171))+r"""}\par
\hypertarget{orig:IV4:169}{}

""" + body
