"""过渡到射影极限的性质"""
from delta import apply
import re


def revise(book):
    return apply(book,'r597')


def reader(book):
    i=book.index(r'\subsection{过渡到射影极限的性质}',book.index(r'\chapter{概形与概形态射的局部研究}'))
    body=book[i:book.index(r'\subsection[正则序列与深度]',i)]
    assert body.count(r'\egas{')==3 and body.count(r'\egap{')==0
    assert body.count(r'\tag{')==0 and body.count(r'\begin{tikzcd}')==0
    body=re.sub(r'\\ega[ps]\{(19\.\d+\.[\d.]+)\}(?:\{[^{}]*\})?',lambda m:m[0]+r'\hypertarget{r597:'+m[1]+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:IV-19:(19\.8\.[123])\}',lambda m:r'\hyperlink{r597:'+m[1]+'}',body)
    body=body.replace(r'\subsection{过渡到射影极限的性质}\label{toc:iv4:53}',r'\subsection*{19.8\quad 过渡到射影极限的性质}')
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-19}
\markboth{第四章第四分册}{过渡到射影极限的性质}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(219,222))+r"""}\par
\hypertarget{orig:IV4:219}{}

""" + body
