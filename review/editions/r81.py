"""IV 21.10.17–19. Norms and the projection formula."""
import re
from delta import apply

def revise(book):
    return apply(book,'r81')

def reader(book):
    i=book.index(r'\egas{21.10.17}',book.index('% BEGIN section21-10d-body.tex'))
    body=book[i:book.index(r'\subsection{正则局部环的析因性}',i)]
    assert body.count(r'\label{eq:IV-21:')==10
    assert body.count(r'\begin{tikzcd}')==1
    def item(m):
        key=m[2] or m[3]
        return m[0]+r'\hypertarget{r81:'+key+'}{}'
    body=re.sub(r'(\\egap\{(21\.[\d.]+)\}|\\egas\{(21\.[\d.]+)\}\{[^{}]+\})',item,body)
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-21}
\markboth{第四章第四分册}{余维1循环的逆像与直像}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(297,303))+r"""}\par
\hypertarget{orig:IV4:297}{}
\subsection*{21.10\quad 余维1循环的逆像与直像（续）}
""" + body.replace(r'\hyperlink{new:IV-21:21.10.',r'\hyperlink{r81:21.10.')
