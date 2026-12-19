"""正则浸入与横截余维"""
from delta import apply
import re


def revise(book):
    return apply(book,'r533')


def reader(book):
    i=book.index(r'\section{正则浸入与法向平坦性}',book.index(r'\chapter{概形与概形态射的局部研究}'))
    body=book[i:book.index(r'\egas{19.1.5}',i)]
    assert body.count(r'\egas{')==4 and body.count(r'\egap{')==0
    assert body.count(r'\tag{')==1 and body.count(r'\begin{tikzcd}')==0
    body=re.sub(r'\\ega[ps]\{(19\.\d+\.[\d.]+)\}(?:\{[^{}]*\})?',lambda m:m[0]+r'\hypertarget{r533:'+m[1]+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:IV-19:(19\.1\.[1-4])\}',lambda m:r'\hyperlink{r533:'+m[1]+'}',body)
    body=body.replace(r'\section{正则浸入与法向平坦性}\label{toc:iv4:45}',r'\section*{19\quad 正则浸入与法向平坦性}')
    body=body.replace(r'\subsection{正则浸入的性质}\label{toc:iv4:46}',r'\subsection*{19.1\quad 正则浸入的性质}')
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-19}
\markboth{第四章第四分册}{正则浸入与横截余维}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(185,187))+r"""}\par
\hypertarget{orig:IV4:185}{}

""" + body + "\n\\endgroup\n"
