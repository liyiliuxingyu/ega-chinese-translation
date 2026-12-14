"""IV 20.3.8 through 20.3.8.6. Descent and maximal points of inverse limits."""
from delta import apply
import re


def revise(book):
    return apply(book,'r149')


def reader(book):
    a=book.index(r'\subsection{伪态射的复合}\label{toc:iv4:59}')
    defs=book[book.index(r'\begingroup',a):book.index(r'\egap{20.3.1}',a)]
    i=book.index(r'\egas{20.3.8}{命题}',a)
    body=book[i:book.index(r'\egas{20.3.8.7}',i)]
    assert body.count(r'\tag{')==1 and body.count(r'\label{eq:IV:20.')==1
    assert body.count(r'\egas{')==4 and body.count(r'\egap{')==2
    body=re.sub(r'\\ega[ps]\{(20\.3\.8(?:\.[2-6])?)\}(?:\{命题\}|\{引理\})?',
                lambda m:m[0]+r'\hypertarget{r149:'+m[1]+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:IV-20:(20\.3\.8(?:\.[2-6])?)\}',lambda m:r'\hyperlink{r149:'+m[1]+'}',body)
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-20}
\markboth{第四章第四分册}{伪态射与射影极限}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(239,242))+r"""}\par
\hypertarget{orig:IV4:239}{}
\subsection*{20.3\quad 伪态射的复合（续）}
""" + defs + body + r'\endgroup'
