"""IV 21.5, with a counterexample to a uniform denominator in case I."""
import re
from delta import apply

def revise(book):
    return apply(book,'r54')

def reader(book):
    i=book.index(r'\subsection{除子的直像}\label{toc:iv4:68}',book.index('% BEGIN section21-5-body.tex'))
    body=book[i:book.index('% END section21-5-body.tex',i)]
    assert body.count(r'\label{eq:IV-21:')==10
    body=re.sub(r'(\\egap\{(21\.[\d.]+)\}|\\egas\{(21\.[\d.]+)\}\{[^{}]+\})',
                lambda m:m[0]+r'\hypertarget{r54:'+(m[2] or m[3])+'}{}',body)
    body=body.replace(r'\subsection{除子的直像}',r'\subsection*{21.5\quad 除子的直像}')
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-21}
\markboth{第四章第四分册}{除子的直像}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad \hyperlink{r54:267}{267}\enspace \hyperlink{orig:IV4:268}{268}\enspace \hyperlink{orig:IV4:269}{269}\enspace \hyperlink{orig:IV4:270}{270}}\par
\hypertarget{r54:267}{}
""" + body.replace(r'\hyperlink{new:IV-21:21.5.',r'\hyperlink{r54:21.5.')
