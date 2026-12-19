"""亨泽尔化与卓越环"""
from delta import apply
import re


def revise(book):
    return apply(book,'r409')


def reader(book):
    i=book.index(r'\subsection{亨泽尔化与卓越环}')
    body=book[i:book.index(r'\subsection{严格局部环与严格亨泽尔化}',i)]
    assert body.count(r'\egas{')==7 and body.count(r'\egap{')==1
    assert body.count(r'\tag{')==0 and body.count(r'\begin{tikzcd}')==0
    body=re.sub(r'\\ega[ps]\{(18\.\d+\.[\d.]+)\}(?:\{[^{}]*\})?',lambda m:m[0]+r'\hypertarget{r409:'+m[1]+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:IV-18:(18\.7\.(?:[1-7]|5\.1))\}',lambda m:r'\hyperlink{r409:'+m[1]+'}',body)
    body=body.replace(r'\subsection{亨泽尔化与卓越环}\label{toc:iv4:39}',r'\subsection*{18.7\quad 亨泽尔化与卓越环}')
    body=body.replace(r'\par\noindent\textit{译者补证（两份谱',r'\clearpage\noindent\textit{译者补证（两份谱')
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-18}
\markboth{第四章第四分册}{亨泽尔化与卓越环}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(142,145))+r"""}\par
\hypertarget{orig:IV4:142}{}
\providecommand{\egah}[1]{{}^{\mathrm h}\!#1}
\providecommand{\egahs}[1]{{}^{\mathrm{hs}}\!#1}
""" + body
