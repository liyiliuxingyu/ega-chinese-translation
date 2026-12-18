"""正则浸入与余法层的正合列"""
from delta import apply
import re


def revise(book):
    return apply(book,'r241')


def reader(book):
    i=book.index(r'\egas{16.9.10}')
    body=book[i:book.index(r'\subsection{微分光滑态射}',i)]
    assert body.count(r'\egas{')==6 and body.count(r'\egap{')==0
    assert body.count(r'\tag{')==5 and body.count(r'\begin{tikzcd}')==0
    body=re.sub(r'\\ega[ps]\{(16\.\d+\.[\d.]+)\}(?:\{[^{}]*\})?',lambda m:m[0]+r'\hypertarget{r241:'+m[1]+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:IV-16:(16\.9\.1(?:0|1|2|3(?:\.[25])?))\}',lambda m:r'\hyperlink{r241:'+m[1]+'}',body)
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-16}
\markboth{第四章第四分册}{正则浸入与余法层的正合列}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(49,52))+r"""}\par
\hypertarget{orig:IV4:49}{}
\subsection*{16.9\quad 正则浸入与拟正则浸入（续）}
""" + body
