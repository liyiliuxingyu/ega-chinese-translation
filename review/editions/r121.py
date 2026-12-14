"""IV 21.15. Relative divisors and base change."""
import re
from delta import apply

def revise(book):
    return apply(book,'r121')

def reader(book):
    i=book.index(r'\begingroup',book.index('% BEGIN section21-15a-body.tex'))
    body=book[i:book.index('% END section21-15f-body.tex',i)]
    assert body.count(r'\label{eq:IV:')==3
    assert body.count(r'\begin{proof}')==3
    assert body.count(r'\egas{21.15.')+body.count(r'\egap{21.15.')==10
    body=body.replace(r'\subsection{相对除子}\label{toc:iv4:78}',r'\subsection*{21.15\quad 相对除子}')
    def item(m):
        key=m[2] or m[3]
        return m[0]+r'\hypertarget{r121:'+key+'}{}'
    body=re.sub(r'(\\egap\{(21\.[\d.]+)\}|\\egas\{(21\.[\d.]+)\}\{[^{}]+\})',item,body)
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-21}
\markboth{第四章第四分册}{相对除子}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(329,333))+r"""}\par
\hypertarget{orig:IV4:329}{}


""" + re.sub(r'\\hyperlink\{new:IV-21:(21\.15\.[1-9])\}',lambda m:r'\hyperlink{r121:'+m[1]+'}',body)
