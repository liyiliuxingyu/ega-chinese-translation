"""IV 21.13.10–16. Descent, torsors and cycles."""
import re
from delta import apply

def revise(book):
    return apply(book,'r105')

def reader(book):
    i=book.index(r'\begingroup',book.index('% BEGIN section21-13e-body.tex'))
    body=book[i:book.index('% END section21-13i-body.tex',i)]
    assert body.count(r'\label{eq:IV:')==0
    assert body.count(r'\begin{proof}')==0
    assert body.count(r'\egas{21.13.')+body.count(r'\egap{21.13.')==8
    def item(m):
        key=m[2] or m[3]
        return m[0]+r'\hypertarget{r105:'+key+'}{}'
    body=re.sub(r'(\\egap\{(21\.[\d.]+)\}|\\egas\{(21\.[\d.]+)\}\{[^{}]+\})',item,body)
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-21}
\markboth{第四章第四分册}{旁析因性、扭子与余维一循环}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(319,324))+r"""}\par
\hypertarget{orig:IV4:319}{}

\subsection*{21.13\quad 旁析因偶与旁析因局部环（续）}
""" + re.sub(r'\\hyperlink\{new:IV-21:(21\.13\.1[0-6])\}',lambda m:r'\hyperlink{r105:'+m[1]+'}',body)
