"""平坦态射或光滑态射的拟截面"""
from delta import apply
import re


def revise(book):
    return apply(book,'r345')


def reader(book):
    i=book.index(r'\subsection{平坦态射或光滑态射的拟截面}')
    body=book[i:book.index(r'\renewcommand{\newscope}{IV-18}',i)]
    assert body.count(r'\egas{')==6 and body.count(r'\egap{')==0
    assert body.count(r'\tag{')==0 and body.count(r'\begin{tikzcd}')==2
    body=re.sub(r'\\ega[ps]\{(17\.\d+\.[\d.]+)\}(?:\{[^{}]*\})?',lambda m:m[0]+r'\hypertarget{r345:'+m[1]+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:IV-17:(17\.16\.[1-6])\}',lambda m:r'\hyperlink{r345:'+m[1]+'}',body)
    body=body.replace(r'\subsection{平坦态射或光滑态射的拟截面}\label{toc:iv4:31}',r'\subsection*{17.16\quad 平坦态射或光滑态射的拟截面}')
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-17}
\markboth{第四章第四分册}{平坦态射或光滑态射的拟截面}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(105,110))+r"""}\par
\hypertarget{orig:IV4:105}{}

""" + body
