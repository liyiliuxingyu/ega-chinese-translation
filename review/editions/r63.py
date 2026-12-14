"""IV 21.7. Positive cycles of codimension one."""
import re
from delta import apply

def revise(book):
    return apply(book,'r63')

def reader(book):
    i=book.index(r'\subsection{用子预概形解释余维1的正循环}',book.index('% BEGIN section21-7-body.tex'))
    body=book[i:book.index('% END section21-7-body.tex',i)]
    assert body.count(r'\label{eq:IV-21:')==1 and body.count(r'\begin{tikzcd}')==0
    body=re.sub(r'(\\egap\{(21\.[\d.]+)\}|\\egas\{(21\.[\d.]+)\}\{[^{}]+\})',
                lambda m:m[0]+r'\hypertarget{r63:'+(m[2] or m[3])+'}{}',body)
    body=body.replace(r'\subsection{用子预概形解释余维1的正循环}',r'\subsection*{21.7\quad 用子预概形解释余维1的正循环}')
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-21}
\markboth{第四章第四分册}{用子预概形解释余维1的正循环}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(277,281))+r"""}\par
\hypertarget{orig:IV4:277}{}
""" + body.replace(r'\hyperlink{new:IV-21:21.7.',r'\hyperlink{r63:21.7.')
