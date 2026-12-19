"""有限代数的平展判据"""
from delta import apply
import re


def revise(book):
    return apply(book,'r373')


def reader(book):
    i=book.index(r'\egas{18.4.14}')
    body=book[i:book.index(r'\subsection[亨泽尔局部环]',i)]
    assert body.count(r'\egas{')==1 and body.count(r'\egap{')==0
    assert body.count(r'\tag{')==0 and body.count(r'\begin{tikzcd}')==0
    body=re.sub(r'\\ega[ps]\{(18\.\d+\.[\d.]+)\}(?:\{[^{}]*\})?',lambda m:m[0]+r'\hypertarget{r373:'+m[1]+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:IV-18:(18\.4\.14)\}',lambda m:r'\hyperlink{r373:'+m[1]+'}',body)
    body=body.replace(r'\par\noindent\textit{译者核验',r'\clearpage\noindent\textit{译者核验',1)
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-18}
\markboth{第四章第四分册}{有限代数的平展判据}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(124,126))+r"""}\par
\hypertarget{orig:IV4:124}{}

""" + body
