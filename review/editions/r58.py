"""IV 21.6. Cycles and divisors, including both squares in 21.6.12.2."""
import re
from delta import apply

def revise(book):
    return apply(book,'r58')

def reader(book):
    i=book.index(r'\subsection{与除子相伴的余维1循环}',book.index('% BEGIN section21-6-body.tex'))
    body=book[i:book.index('% END section21-6-body.tex',i)]
    assert body.count(r'\label{eq:IV-21:')==13 and body.count(r'\begin{tikzcd}')==2
    body=re.sub(r'(\\egap\{(21\.[\d.]+)\}|\\egas\{(21\.[\d.]+)\}\{[^{}]+\})',
                lambda m:m[0]+r'\hypertarget{r58:'+(m[2] or m[3])+'}{}',body)
    body=body.replace(r'\subsection{与除子相伴的余维1循环}',r'\subsection*{21.6\quad 与除子相伴的余维1循环}')
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-21}
\markboth{第四章第四分册}{与除子相伴的余维1循环}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(270,278))+r"""}\par
\hypertarget{orig:IV4:270}{}
""" + body.replace(r'\hyperlink{new:IV-21:21.6.',r'\hyperlink{r58:21.6.')
