"""IV 20.2.1–10. Pseudo-morphisms, separation and schematic density."""
from delta import apply
import re


def revise(book):
    return apply(book,'r137')


def reader(book):
    i=book.index(r'\subsection{伪态射与伪函数}\label{toc:iv4:58}')
    body=book[i:book.index(r'\egas{20.2.11}',i)]
    assert body.count(r'\tag{')==3 and body.count(r'\label{eq:IV:20.')==3
    assert body.count(r'\egas{')==5 and body.count(r'\egap{')==5
    body=re.sub(r'\\ega[ps]\{(20\.2\.\d+)\}(?:\{命题\}|\{注记\}|\{引理\}|\{推论\})?',
                lambda m:m[0]+r'\hypertarget{r137:'+m[1]+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:IV-20:(20\.2\.(?:\d|10))\}',lambda m:r'\hyperlink{r137:'+m[1]+'}',body)
    return r"""\setcounter{chapter}{4}
\setcounter{section}{20}
\setcounter{subsection}{1}
\renewcommand{\newscope}{IV-20}
\markboth{第四章第四分册}{伪态射与伪函数}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(231,235))+r"""}\par
\hypertarget{orig:IV4:231}{}
""" + body
