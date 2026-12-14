"""IV 21.13.1–8. Parafactorial pairs and local rings."""
import re
from delta import apply

def revise(book):
    return apply(book,'r97')

def reader(book):
    i=book.index(r'\begingroup',book.index('% BEGIN section21-13a-body.tex'))
    body=book[i:book.index('% END section21-13c-body.tex',i)]
    assert body.count(r'\label{eq:IV:')==1
    assert body.count(r'\begin{proof}')==2
    assert body.count(r'\egas{21.13.')+body.count(r'\egap{21.13.')==8
    def item(m):
        key=m[2] or m[3]
        return m[0]+r'\hypertarget{r97:'+key+'}{}'
    body=re.sub(r'(\\egap\{(21\.[\d.]+)\}|\\egas\{(21\.[\d.]+)\}\{[^{}]+\})',item,body)
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-21}
\markboth{第四章第四分册}{旁析因偶与旁析因局部环}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(313,318))+r"""}\par
\hypertarget{orig:IV4:313}{}

""" + body.replace(r'\subsection{旁析因偶与旁析因局部环}',r'\subsection*{21.13\quad 旁析因偶与旁析因局部环}').replace(r'\hyperlink{new:IV-21:21.13.',r'\hyperlink{r97:21.13.')
