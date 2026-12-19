"""光滑态射的相对维数"""
from delta import apply
import re


def revise(book):
    return apply(book,'r305')


def reader(book):
    i=book.index(r'\subsection{一个预概形相对于另一预概形光滑时的相对维数}')
    body=book[i:book.index(r'\subsection{光滑预概形之间的光滑态射}',i)]
    assert body.count(r'\egas{')==4 and body.count(r'\egap{')==0
    assert body.count(r'\tag{')==2 and body.count(r'\begin{tikzcd}')==0
    body=re.sub(r'\\ega[ps]\{(17\.\d+\.[\d.]+)\}(?:\{[^{}]*\})?',lambda m:m[0]+r'\hypertarget{r305:'+m[1]+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:IV-17:(17\.10\.[1-4])\}',lambda m:r'\hyperlink{r305:'+m[1]+'}',body)
    body=body.replace(r'\subsection{一个预概形相对于另一预概形光滑时的相对维数}\label{toc:iv4:25}',r'\subsection*{17.10\quad 一个预概形相对于另一预概形光滑时的相对维数}')
    note=r'\noindent\textit{译者补证（扩域与有理点）。}'
    assert body.count(note)==1
    body=body.replace(note,r'\clearpage'+note)
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-17}
\markboth{第四章第四分册}{光滑态射的相对维数}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(81,83))+r"""}\par
\hypertarget{orig:IV4:81}{}

""" + body
