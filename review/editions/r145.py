"""IV 20.3.1–7. Composing pseudo-morphisms and restricting to local schemes."""
from delta import apply
import re


def revise(book):
    return apply(book,'r145')


def reader(book):
    i=book.index(r'\subsection{伪态射的复合}\label{toc:iv4:59}')
    body=book[i:book.index(r'\egas{20.3.8}',i)]
    assert body.count(r'\tag{')==2 and body.count(r'\label{eq:IV:20.')==2
    assert body.count(r'\egas{')==2 and body.count(r'\egap{')==5
    body=re.sub(r'\\ega[ps]\{(20\.3\.[1-7])\}(?:\{命题\})?',
                lambda m:m[0]+r'\hypertarget{r145:'+m[1]+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:IV-20:(20\.3\.[1-7])\}',lambda m:r'\hyperlink{r145:'+m[1]+'}',body)
    return r"""\setcounter{chapter}{4}
\setcounter{section}{20}
\setcounter{subsection}{2}
\renewcommand{\newscope}{IV-20}
\markboth{第四章第四分册}{伪态射的复合}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(237,240))+r"""}\par
\hypertarget{orig:IV4:237}{}
""" + body + r'\endgroup'
