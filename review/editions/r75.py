"""IV 21.10.1–9. Pullback of codimension one cycles."""
import re
from delta import apply

def revise(book):
    return apply(book,'r75')

def reader(book):
    i=book.index(r'\subsection{余维1循环的逆像与直像}',book.index('% BEGIN section21-10a-body.tex'))
    body=book[i:book.index('% END section21-10a-body.tex',i)]
    assert body.count(r'\label{eq:IV-21:')==4 and body.count(r'\begin{tikzcd}')==1
    body=re.sub(r'(\\egap\{(21\.[\d.]+)\}|\\egas\{(21\.[\d.]+)\}\{[^{}]+\})',
                lambda m:m[0]+r'\hypertarget{r75:'+(m[2] or m[3])+'}{}',body)
    body=body.replace(r'\subsection{余维1循环的逆像与直像}',r'\subsection*{21.10\quad 余维1循环的逆像与直像}')
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-21}
\markboth{第四章第四分册}{余维1循环的逆像与直像}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(289,294))+r"""}\par
\hypertarget{orig:IV4:289}{}
""" + body.replace(r'\hyperlink{new:IV-21:21.10.',r'\hyperlink{r75:21.10.')
