"""正则序列与深度"""
from delta import apply
import re


def revise(book):
    return apply(book,'r601')


def reader(book):
    i=book.index(r'\subsection[正则序列与深度]',book.index(r'\chapter{概形与概形态射的局部研究}'))
    body=book[i:book.index(r'\egas{19.9.8}',i)]
    assert body.count(r'\egas{')==6 and body.count(r'\egap{')==1
    assert body.count(r'\tag{')==3 and body.count(r'\begin{tikzcd}')==0
    body=re.sub(r'\\ega[ps]\{(19\.\d+\.[\d.]+)\}(?:\{[^{}]*\})?',lambda m:m[0]+r'\hypertarget{r601:'+m[1]+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:IV-19:(19\.9\.[1-7])\}',lambda m:r'\hyperlink{r601:'+m[1]+'}',body)
    body=body.replace(r'\subsection[正则序列与深度]{$\F$-正则序列与深度}\label{toc:iv4:54}',r'\subsection*{19.9\quad $\F$-正则序列与深度}')
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-19}
\markboth{第四章第四分册}{正则序列与深度}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(222,225))+r"""}\par
\hypertarget{orig:IV4:222}{}

""" + body
