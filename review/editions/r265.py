"""光滑态射、非分歧态射、平展态射"""
from delta import apply
import re


def revise(book):
    return apply(book,'r265')


def reader(book):
    i=book.index(r'\subsection{光滑态射、非分歧态射、平展态射}')
    body=book[i:book.index(r'\subsection{非分歧态射的刻画}',i)]
    assert body.count(r'\egas{')==9 and body.count(r'\egap{')==0
    assert body.count(r'\tag{')==0 and body.count(r'\begin{tikzcd}')==0
    body=re.sub(r'\\ega[ps]\{(17\.\d+\.[\d.]+)\}(?:\{[^{}]*\})?',lambda m:m[0]+r'\hypertarget{r265:'+m[1]+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:IV-17:(17\.3\.[1-9])\}',lambda m:r'\hyperlink{r265:'+m[1]+'}',body)
    assert body.count(r'\origfootnote{')==1
    body=body.replace(r'\subsection{光滑态射、非分歧态射、平展态射}\label{toc:iv4:18}',r'\subsection*{17.3\quad 光滑态射、非分歧态射、平展态射}')
    body=body.replace(r'\hypertarget{orig:IV4:62}{}',r'\Needspace{7\baselineskip}\hypertarget{orig:IV4:62}{}')
    body=body.replace(r'\egas{17.3.9}',r'\Needspace{17\baselineskip}\egas{17.3.9}')
    body=r'\interfootnotelinepenalty=10000 '+body
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-17}
\markboth{第四章第四分册}{光滑态射、非分歧态射、平展态射}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(61,63))+r"""}\par
\hypertarget{orig:IV4:61}{}

""" + body
