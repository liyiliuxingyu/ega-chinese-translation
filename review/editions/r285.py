"""平展态射的刻画"""
from delta import apply
import re


def revise(book):
    return apply(book,'r285')


def reader(book):
    i=book.index(r'\subsection{平展态射的刻画}')
    body=book[i:book.index(r'\subsection{下降、取极限及可构造性的性质}',i)]
    assert body.count(r'\egas{')==4 and body.count(r'\egap{')==0
    assert body.count(r'\tag{')==0 and body.count(r'\begin{tikzcd}')==0
    body=re.sub(r'\\ega[ps]\{(17\.\d+\.[\d.]+)\}(?:\{[^{}]*\})?',lambda m:m[0]+r'\hypertarget{r285:'+m[1]+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:IV-17:(17\.6\.[1-4])\}',lambda m:r'\hyperlink{r285:'+m[1]+'}',body)
    body=body.replace(r'\subsection{平展态射的刻画}\label{toc:iv4:21}',r'\subsection*{17.6\quad 平展态射的刻画}')
    body=body.replace(r'\egas{17.6.3}',r'\clearpage\egas{17.6.3}')
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-17}
\markboth{第四章第四分册}{平展态射的刻画}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(70,72))+r"""}\par
\hypertarget{orig:IV4:70}{}

""" + body
