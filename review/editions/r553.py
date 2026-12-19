"""相对完全交（平坦情形）"""
from delta import apply
import re


def revise(book):
    return apply(book,'r553')


def reader(book):
    i=book.index(r'\subsection{相对完全交（平坦情形）}',book.index(r'\chapter{概形与概形态射的局部研究}'))
    body=book[i:book.index(r'\egas{19.3.5}',i)]
    assert body.count(r'\egas{')==5 and body.count(r'\egap{')==0
    assert body.count(r'\tag{')==0 and body.count(r'\begin{tikzcd}')==0
    body=re.sub(r'\\ega[ps]\{(19\.\d+\.[\d.]+)\}(?:\{[^{}]*\})?',lambda m:m[0]+r'\hypertarget{r553:'+m[1]+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:IV-19:(19\.3\.(?:[1-4]|2\.1))\}',lambda m:r'\hyperlink{r553:'+m[1]+'}',body)
    body=body.replace(r'\subsection{相对完全交（平坦情形）}\label{toc:iv4:48}',r'\subsection*{19.3\quad 相对完全交（平坦情形）}')
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-19}
\markboth{第四章第四分册}{相对完全交（平坦情形）}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(194,196))+r"""}\par

""" + body
