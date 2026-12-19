"""平展局部化对拟有限态射的应用（先前结果的推广）"""
from delta import apply
import re


def revise(book):
    return apply(book,'r517')


def reader(book):
    i=book.index(r'\subsection{平展局部化对拟有限态射的应用（先前结果的推广）}',book.index(r'\chapter{概形与概形态射的局部研究}'))
    body=book[i:book.index(r'\egas{18.12.4}',i)]
    assert body.count(r'\egas{')==3 and body.count(r'\egap{')==0
    assert body.count(r'\tag{')==0 and body.count(r'\begin{tikzcd}')==0
    body=re.sub(r'\\ega[ps]\{(18\.\d+\.[\d.]+)\}(?:\{[^{}]*\})?',lambda m:m[0]+r'\hypertarget{r517:'+m[1]+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:IV-18:(18\.12\.[123])\}',lambda m:r'\hyperlink{r517:'+m[1]+'}',body)
    body=body.replace(r'\subsection{平展局部化对拟有限态射的应用（先前结果的推广）}\label{toc:iv4:44}',r'\subsection*{18.12\quad 平展局部化对拟有限态射的应用（先前结果的推广）}')
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-18}
\markboth{第四章第四分册}{平展局部化对拟有限态射的应用（先前结果的推广）}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(181,183))+r"""}\par
\hypertarget{orig:IV4:181}{}

""" + body
