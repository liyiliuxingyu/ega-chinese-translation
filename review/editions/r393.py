"""亨泽尔化"""
from delta import apply
import re


def revise(book):
    return apply(book,'r393')


def reader(book):
    i=book.index(r'\subsection{亨泽尔化}')
    body=book[i:book.index(r'\egas{18.6.6}',i)]
    assert body.count(r'\egas{')==3 and body.count(r'\egap{')==2
    assert body.count(r'\tag{')==0 and body.count(r'\begin{tikzcd}')==0
    body=re.sub(r'\\ega[ps]\{(18\.\d+\.[\d.]+)\}(?:\{[^{}]*\})?',lambda m:m[0]+r'\hypertarget{r393:'+m[1]+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:IV-18:(18\.6\.(?:1|2|3|4|5))\}',lambda m:r'\hyperlink{r393:'+m[1]+'}',body)
    body=body.replace(r'\subsection{亨泽尔化}\label{toc:iv4:38}',r'\subsection*{18.6\quad 亨泽尔化}')
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-18}
\markboth{第四章第四分册}{亨泽尔化}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(135,138))+r"""}\par
\hypertarget{orig:IV4:135}{}

""" + body
