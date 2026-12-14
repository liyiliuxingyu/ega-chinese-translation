"""IV 21.12.11–17. Purity and isomorphism of fibres."""
import re
from delta import apply

def revise(book):
    return apply(book,'r93')

def reader(book):
    i=book.index(r'\begingroup',book.index('% BEGIN section21-12c-body.tex'))
    body=book[i:book.index('% END section21-12d-body.tex',i)]
    assert body.count(r'\label{eq:IV:')==0
    assert body.count(r'\begin{proof}')==2
    assert body.count(r'\egas{21.12.')+body.count(r'\egap{21.12.')==7
    def item(m):
        key=m[2] or m[3]
        return m[0]+r'\hypertarget{r93:'+key+'}{}'
    body=re.sub(r'(\\egap\{(21\.[\d.]+)\}|\\egas\{(21\.[\d.]+)\}\{[^{}]+\})',item,body)
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-21}
\markboth{第四章第四分册}{范德瓦尔登纯性定理与纤维同构}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(309,314))+r"""}\par
\hypertarget{orig:IV4:309}{}

\subsection*{21.12\quad 双有理态射分歧集的范德瓦尔登纯性定理（续）}
""" + re.sub(r'\\hyperlink\{new:IV-21:(21\.12\.1[1-7])\}',lambda m:r'\hyperlink{r93:'+m[1]+'}',body)
