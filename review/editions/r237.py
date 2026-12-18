"""正则浸入与拟正则浸入"""
from delta import apply
import re


def revise(book):
    return apply(book,'r237')


def reader(book):
    i=book.index(r'\subsection{正则浸入与拟正则浸入}')
    body=book[i:book.index(r'\egas{16.9.10}',i)]
    assert body.count(r'\egas{')==8 and body.count(r'\egap{')==1
    assert body.count(r'\tag{')==1 and body.count(r'\begin{tikzcd}')==0
    body=re.sub(r'\\ega[ps]\{(16\.\d+\.[\d.]+)\}(?:\{[^{}]*\})?',lambda m:m[0]+r'\hypertarget{r237:'+m[1]+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:IV-16:(16\.9\.[1-9])\}',lambda m:r'\hyperlink{r237:'+m[1]+'}',body)
    body=body.replace(r'\subsection{正则浸入与拟正则浸入}\label{toc:iv4:11}',r'\subsection*{16.9\quad 正则浸入与拟正则浸入}')
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-16}
\markboth{第四章第四分册}{正则浸入与拟正则浸入}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(46,50))+r"""}\par
\hypertarget{orig:IV4:46}{}

""" + body
