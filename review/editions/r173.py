"""IV 20.5.5–8. Composition and change of base for relative pseudo-morphisms."""
from delta import apply
import re


def revise(book):
    return apply(book,'r173')


def reader(book):
    a=book.index(r'\subsection{相对伪态射}\label{toc:iv4:61}')
    defs=book[book.rindex(r'\begingroup',0,a):a]
    i=book.index(r'\egap{20.5.5}',a)
    body=book[i:book.index(r'\endgroup',i)]
    assert body.count(r'\egap{')==4 and defs.count(r'\newcommand{')==3
    body=re.sub(r'\\egap\{(20\.5\.[5-8])\}',
                lambda m:m[0]+r'\hypertarget{r173:'+m[1]+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:IV-20:(20\.5\.[5-8])\}',lambda m:r'\hyperlink{r173:'+m[1]+'}',body)
    body=body.replace(r'\egap{20.5.8}',r'\Needspace{18\baselineskip}\egap{20.5.8}')
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-20}
\markboth{第四章第四分册}{相对伪态射的复合与换底}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(250,252))+r"""}\par
\hypertarget{orig:IV4:250}{}
\subsection*{20.5\quad 相对伪态射（续）}
""" + defs + body + r'\endgroup'
