"""IV 20.3.8.7–10. Equalizers, local domains and descent of morphisms."""
from delta import apply
import re


def revise(book):
    return apply(book,'r153')


def reader(book):
    a=book.index(r'\subsection{伪态射的复合}\label{toc:iv4:59}')
    defs=book[book.index(r'\begingroup',a):book.index(r'\egap{20.3.1}',a)]
    i=book.index(r'\egas{20.3.8.7}',a)
    body=book[i:book.index(r'\egas{20.3.11}',i)]
    assert body.count(r'\egas{')==4 and not body.count(r'\tag{')
    body=re.sub(r'\\egas\{(20\.3\.[\d.]+)\}\{(?:注记|引理|推论)\}',
                lambda m:m[0]+r'\hypertarget{r153:'+m[1]+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:IV-20:(20\.3\.(?:8\.[78]|9|10))\}',lambda m:r'\hyperlink{r153:'+m[1]+'}',body)
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-20}
\markboth{第四章第四分册}{重合预概形与态射的下降}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad
\hyperlink{orig:IV4:241}{241}\enspace\hyperlink{orig:IV4:242}{242}}\par
\hypertarget{orig:IV4:241}{}
\subsection*{20.3\quad 伪态射的复合（续）}
""" + defs + body + r'\endgroup'
