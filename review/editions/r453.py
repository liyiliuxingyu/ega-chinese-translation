"""几何单支或正规预概形上的平展预概形"""
from delta import apply
import re


def revise(book):
    return apply(book,'r453')


def reader(book):
    i=book.index(r'\subsection{几何单支或正规预概形上的平展预概形}',book.index(r'\chapter{概形与概形态射的局部研究}'))
    body=book[i:book.index(r'\egas{18.10.3.1}',i)]
    assert body.count(r'\egas{')==3 and body.count(r'\egap{')==0
    assert body.count(r'\tag{')==0 and body.count(r'\begin{tikzcd}')==0
    body=re.sub(r'\\ega[ps]\{(18\.\d+\.[\d.]+)\}(?:\{[^{}]*\})?',lambda m:m[0]+r'\hypertarget{r453:'+m[1]+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:IV-18:(18\.10\.[123])\}',lambda m:r'\hyperlink{r453:'+m[1]+'}',body)
    body=body.replace(r'\subsection{几何单支或正规预概形上的平展预概形}\label{toc:iv4:42}',r'\subsection*{18.10\quad 几何单支或正规预概形上的平展预概形}')
    body=body.replace(r'\egas{18.10.3}',r'\Needspace{24\baselineskip}\egas{18.10.3}')
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-18}
\markboth{第四章第四分册}{几何单支或正规预概形上的平展预概形}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(157,160))+r"""}\par
\hypertarget{orig:IV4:157}{}

""" + body + "\n\\endgroup\n"
