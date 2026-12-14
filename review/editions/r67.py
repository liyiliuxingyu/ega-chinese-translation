"""IV 21.8. Divisors and normalization."""
import re
from delta import apply

def revise(book):
    return apply(book,'r67')

def reader(book):
    i=book.index(r'\subsection{除子与正规化}',book.index('% BEGIN section21-8-body.tex'))
    body=book[i:book.index('% END section21-8-body.tex',i)]
    assert body.count(r'\label{eq:IV-21:')==4 and body.count(r'\begin{tikzcd}')==2
    body=re.sub(r'(\\egap\{(21\.[\d.]+)\}|\\egas\{(21\.[\d.]+)\}\{[^{}]+\})',
                lambda m:m[0]+r'\hypertarget{r67:'+(m[2] or m[3])+'}{}',body)
    body=body.replace(r'\subsection{除子与正规化}',r'\subsection*{21.8\quad 除子与正规化}')
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-21}
\markboth{第四章第四分册}{除子与正规化}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(280,285))+r"""}\par
\hypertarget{orig:IV4:280}{}
""" + body.replace(r'\hyperlink{new:IV-21:21.8.',r'\hyperlink{r67:21.8.')
