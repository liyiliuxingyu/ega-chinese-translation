"""底为域的预概形"""
from delta import apply
import re


def revise(book):
    return apply(book,'r333')


def reader(book):
    i=book.index(r'\subsection{底为域的预概形}')
    body=book[i:book.index(r'\egas{17.15.8}',i)]
    assert body.count(r'\egas{')==7 and body.count(r'\egap{')==0
    assert body.count(r'\tag{')==0 and body.count(r'\begin{tikzcd}')==0
    body=re.sub(r'\\ega[ps]\{(17\.\d+\.[\d.]+)\}(?:\{[^{}]*\})?',lambda m:m[0]+r'\hypertarget{r333:'+m[1]+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:IV-17:(17\.15\.[1-7])\}',lambda m:r'\hyperlink{r333:'+m[1]+'}',body)
    body=body.replace(r'\subsection{底为域的预概形}\label{toc:iv4:30}',r'\subsection*{17.15\quad 底为域的预概形}')
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-17}
\markboth{第四章第四分册}{底为域的预概形}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(99,102))+r"""}\par
\hypertarget{orig:IV4:99}{}

""" + body
