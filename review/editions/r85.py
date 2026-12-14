"""IV 21.11. Factoriality of regular local rings."""
import re
from delta import apply

def revise(book):
    return apply(book,'r85')

def reader(book):
    i=book.index(r'\subsection{正则局部环的析因性}',book.index('% BEGIN section21-10e-11-body.tex'))
    body=book[i:book.index('% END section21-10e-11-body.tex',i)]
    assert body.count(r'\label{eq:IV:')==1
    assert body.count(r'\egas{21.11.')==2
    def item(m):
        key=m[2] or m[3]
        return m[0]+r'\hypertarget{r85:'+key+'}{}'
    body=re.sub(r'(\\egap\{(21\.[\d.]+)\}|\\egas\{(21\.[\d.]+)\}\{[^{}]+\})',item,body)
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-21}
\markboth{第四章第四分册}{正则局部环的析因性}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(302,305))+r"""}\par
\hypertarget{orig:IV4:302}{}

""" + body.replace(r'\subsection{正则局部环的析因性}',r'\subsection*{21.11\quad 正则局部环的析因性}').replace(r'\hyperlink{new:IV-21:21.11.',r'\hyperlink{r85:21.11.')
