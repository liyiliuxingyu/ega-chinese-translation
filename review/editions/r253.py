"""特征零时微分光滑态射的雅可比判据"""
from delta import apply
import re


def revise(book):
    return apply(book,'r253')


def reader(book):
    i=book.index(r'\subsection{特征零的情形')
    body=book[i:book.index(r'\renewcommand{\newscope}{IV-17}',i)]
    assert body.count(r'\egas{')==1 and body.count(r'\egap{')==2
    assert body.count(r'\tag{')==0 and body.count(r'\begin{tikzcd}')==0
    body=re.sub(r'\\ega[ps]\{(16\.\d+\.[\d.]+)\}(?:\{[^{}]*\})?',lambda m:m[0]+r'\hypertarget{r253:'+m[1]+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:IV-16:(16\.12\.[1-3])\}',lambda m:r'\hyperlink{r253:'+m[1]+'}',body)
    body=body.replace(r'\subsection{特征零的情形：微分光滑态射的雅可比判据}\label{toc:iv4:14}',r'\subsection*{16.12\quad 特征零的情形：微分光滑态射的雅可比判据}')
    body=body.replace(r'\egap{16.12.3}',r'\Needspace{18\baselineskip}\egap{16.12.3}')
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-16}
\markboth{第四章第四分册}{特征零时微分光滑态射的雅可比判据}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(55,57))+r"""}\par
\hypertarget{orig:IV4:55}{}

""" + body
