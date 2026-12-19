"""截面函子与幂等元"""
from delta import apply
import re


def revise(book):
    return apply(book,'r377')


def reader(book):
    i=book.index(r'\subsection[亨泽尔局部环]')
    body=book[i:book.index(r'\egas{18.5.4}',i)]
    assert body.count(r'\egas{')==1 and body.count(r'\egap{')==2
    assert body.count(r'\tag{')==2 and body.count(r'\begin{tikzcd}')==0
    body=re.sub(r'\\ega[ps]\{(18\.\d+\.[\d.]+)\}(?:\{[^{}]*\})?',lambda m:m[0]+r'\hypertarget{r377:'+m[1]+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:IV-18:(18\.5\.(?:1|2|3))\}',lambda m:r'\hyperlink{r377:'+m[1]+'}',body)
    body=body.replace(r'\subsection[亨泽尔局部环]{亨泽尔局部环',r'\subsection*{18.5\quad 亨泽尔局部环')
    body=body.replace(r'\label{toc:iv4:37}', '')
    body=body.replace(r'\par\noindent\textit{译者复核（方程',r'\clearpage\noindent\textit{译者复核（方程')
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-18}
\markboth{第四章第四分册}{截面函子与幂等元}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(125,128))+r"""}\par
\hypertarget{orig:IV4:125}{}

""" + body
