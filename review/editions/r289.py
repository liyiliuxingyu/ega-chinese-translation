"""下降性质"""
from delta import apply
import re


def revise(book):
    return apply(book,'r289')


def reader(book):
    i=book.index(r'\subsection{下降、取极限及可构造性的性质}')
    body=book[i:book.index(r'\egas{17.7.8}',i)]
    assert body.count(r'\egas{')==7 and body.count(r'\egap{')==0
    assert body.count(r'\tag{')==0 and body.count(r'\begin{tikzcd}')==0
    body=re.sub(r'\\ega[ps]\{(17\.\d+\.[\d.]+)\}(?:\{[^{}]*\})?',lambda m:m[0]+r'\hypertarget{r289:'+m[1]+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:IV-17:(17\.7\.[1-7])\}',lambda m:r'\hyperlink{r289:'+m[1]+'}',body)
    body=body.replace(r'\subsection{下降、取极限及可构造性的性质}\label{toc:iv4:22}\hypertarget{orig:IV4:72}{}',r'\subsection*{17.7\quad 下降、取极限及可构造性的性质}')
    for ref in ('17.7.6','17.7.7'):
        key=r'\egas{'+ref+'}'
        body=body.replace(key,r'\clearpage'+key)
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-17}
\markboth{第四章第四分册}{下降性质}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(72,76))+r"""}\par
\hypertarget{orig:IV4:72}{}

""" + body
