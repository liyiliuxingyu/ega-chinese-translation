"""IV 21.9. Divisors in dimension one."""
import re
from delta import apply

def revise(book):
    return apply(book,'r71')

def reader(book):
    i=book.index(r'\subsection{一维预概形上的除子}',book.index('% BEGIN section21-9-body.tex'))
    body=book[i:book.index('% END section21-9-body.tex',i)]
    assert body.count(r'\label{eq:IV-21:')==3 and body.count(r'\begin{tikzcd}')==1
    body=re.sub(r'(\\egap\{(21\.[\d.]+)\}|\\egas\{(21\.[\d.]+)\}\{[^{}]+\})',
                lambda m:m[0]+r'\hypertarget{r71:'+(m[2] or m[3])+'}{}',body)
    body=body.replace(r'\subsection{一维预概形上的除子}',r'\subsection*{21.9\quad 一维预概形上的除子}')
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-21}
\markboth{第四章第四分册}{一维预概形上的除子}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(284,290))+r"""}\par
\hypertarget{orig:IV4:284}{}
""" + body.replace(r'\hyperlink{new:IV-21:21.9.',r'\hyperlink{r71:21.9.')
