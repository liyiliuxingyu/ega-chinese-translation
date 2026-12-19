"""M-正则性的判据"""
from delta import apply
import re


def revise(book):
    return apply(book,'r573')


def reader(book):
    i=book.index(r'\subsection{\texorpdfstring{$M$}{M}-正则性的判据}',book.index(r'\chapter{概形与概形态射的局部研究}'))
    body=book[i:book.index(r'\egap{19.5.4}',i)]
    assert body.count(r'\egas{')==3 and body.count(r'\egap{')==0
    assert body.count(r'\tag{')==1 and body.count(r'\begin{tikzcd}')==0
    body=re.sub(r'\\ega[ps]\{(19\.\d+\.[\d.]+)\}(?:\{[^{}]*\})?',lambda m:m[0]+r'\hypertarget{r573:'+m[1]+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:IV-19:(19\.5\.[1-3])\}',lambda m:r'\hyperlink{r573:'+m[1]+'}',body)
    body=body.replace(r'\subsection{\texorpdfstring{$M$}{M}-正则性的判据}\label{toc:iv4:50}',r'\subsection*{19.5\quad \texorpdfstring{$M$}{M}-正则性的判据}')
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-19}
\markboth{第四章第四分册}{\texorpdfstring{$M$}{M}-正则性的判据}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(204,207))+r"""}\par
\hypertarget{orig:IV4:204}{}

""" + body
