"""有限平展代数"""
from delta import apply
import re


def revise(book):
    return apply(book,'r357')


def reader(book):
    i=book.index(r'\subsection{有限平展代数}')
    body=book[i:book.index(r'\subsection{非分歧态射与平展态射的局部结构}',i)]
    assert body.count(r'\egas{')==5 and body.count(r'\egap{')==0
    assert body.count(r'\tag{')==1 and body.count(r'\begin{tikzcd}')==1
    body=re.sub(r'\\ega[ps]\{(18\.\d+\.[\d.]+)\}(?:\{[^{}]*\})?',lambda m:m[0]+r'\hypertarget{r357:'+m[1]+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:IV-18:(18\.3\.(?:1|2(?:\.1)?|3|4))\}',lambda m:r'\hyperlink{r357:'+m[1]+'}',body)
    body=body.replace(r'\subsection{有限平展代数}\label{toc:iv4:35}',r'\subsection*{18.3\quad 有限平展代数}')
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-18}
\markboth{第四章第四分册}{有限平展代数}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(114,118))+r"""}\par
\hypertarget{orig:IV4:114}{}

""" + body
