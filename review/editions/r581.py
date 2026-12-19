"""相对于滤过商模的正则序列"""
from delta import apply
import re


def revise(book):
    return apply(book,'r581')


def reader(book):
    i=book.index(r'\subsection{相对于滤过商模的正则序列}',book.index(r'\chapter{概形与概形态射的局部研究}'))
    body=book[i:book.index(r'% IV.4，原印212至219，物理211至218',i)]
    assert body.count(r'\egas{')==2 and body.count(r'\egap{')==2
    assert body.count(r'\tag{')==2 and body.count(r'\begin{tikzcd}')==3
    body=re.sub(r'\\ega[ps]\{(19\.\d+\.[\d.]+)\}(?:\{[^{}]*\})?',lambda m:m[0]+r'\hypertarget{r581:'+m[1]+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:IV-19:(19\.6\.[1-4])\}',lambda m:r'\hyperlink{r581:'+m[1]+'}',body)
    body=body.replace(r'\subsection{相对于滤过商模的正则序列}\label{toc:iv4:51}',r'\subsection*{19.6\quad 相对于滤过商模的正则序列}')
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-19}
\markboth{第四章第四分册}{相对于滤过商模的正则序列}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(209,213))+r"""}\par
\hypertarget{orig:IV4:209}{}

""" + body
