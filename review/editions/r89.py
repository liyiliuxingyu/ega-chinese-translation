"""IV 21.12.1–10. Affine hulls and affine open immersions."""
import re
from delta import apply

def revise(book):
    return apply(book,'r89')

def reader(book):
    i=book.index(r'\begingroup',book.index('% BEGIN section21-12a-body.tex'))
    body=book[i:book.index('% END section21-12b-body.tex',i)]
    assert body.count(r'\label{eq:IV:')==6
    assert body.count(r'\begin{tikzcd}')==5
    assert body.count(r'\egas{21.12.')+body.count(r'\egap{21.12.')==9
    def item(m):
        key=m[2] or m[3]
        return m[0]+r'\hypertarget{r89:'+key+'}{}'
    body=re.sub(r'(\\egap\{(21\.[\d.]+)\}|\\egas\{(21\.[\d.]+)\}\{[^{}]+\})',item,body)
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-21}
\markboth{第四章第四分册}{双有理态射分歧集的范德瓦尔登纯性定理}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(304,310))+r"""}\par
\hypertarget{orig:IV4:304}{}

""" + body.replace(r'\subsection{双有理态射分歧集的范德瓦尔登纯性定理}',r'\subsection*{21.12\quad 双有理态射分歧集的范德瓦尔登纯性定理}').replace(r'\hyperlink{new:IV-21:21.12.',r'\hyperlink{r89:21.12.')
