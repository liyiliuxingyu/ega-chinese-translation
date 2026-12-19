"""平展覆盖"""
from delta import apply
import re


def revise(book):
    return apply(book,'r353')


def reader(book):
    i=book.index(r'\subsection{平展覆盖}')
    body=book[i:book.index(r'\subsection{有限平展代数}',i)]
    assert body.count(r'\egas{')==8 and body.count(r'\egap{')==2
    assert body.count(r'\tag{')==8 and body.count(r'\begin{tikzcd}')==0
    body=re.sub(r'\\ega[ps]\{(18\.\d+\.[\d.]+)\}(?:\{[^{}]*\})?',lambda m:m[0]+r'\hypertarget{r353:'+m[1]+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:IV-18:(18\.2\.(?:[1-9]|10))\}',lambda m:r'\hyperlink{r353:'+m[1]+'}',body)
    body=body.replace(r'\subsection{平展覆盖}\label{toc:iv4:34}',r'\subsection*{18.2\quad 平展覆盖}')
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-18}
\markboth{第四章第四分册}{平展覆盖}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(111,115))+r"""}\par
\hypertarget{orig:IV4:111}{}

""" + body
