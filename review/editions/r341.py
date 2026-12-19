"""一维预概形的正规化与光滑性判据"""
from delta import apply
import re


def revise(book):
    return apply(book,'r341')


def reader(book):
    i=book.index(r'\egas{17.15.14}')
    body=book[i:book.index(r'\subsection{平坦态射或光滑态射的拟截面}',i)]
    assert body.count(r'\egas{')==4 and body.count(r'\egap{')==0
    assert body.count(r'\tag{')==0 and body.count(r'\begin{tikzcd}')==1
    body=re.sub(r'\\ega[ps]\{(17\.\d+\.[\d.]+)\}(?:\{[^{}]*\})?',lambda m:m[0]+r'\hypertarget{r341:'+m[1]+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:IV-17:(17\.15\.(?:14(?:\.[12])?|15))\}',lambda m:r'\hyperlink{r341:'+m[1]+'}',body)
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-17}
\markboth{第四章第四分册}{一维预概形的正规化与光滑性判据}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(104,106))+r"""}\par
\hypertarget{orig:IV4:104}{}

""" + body
