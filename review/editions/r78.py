"""IV 21.10.10–16. Rational pullback, direct image and flat base change."""
import re
from delta import apply

def revise(book):
    return apply(book,'r78')

def reader(book):
    i=book.index(r'\egap{21.10.10}',book.index('% BEGIN section21-10b-body.tex'))
    body=book[i:book.index('% END section21-10c-body.tex',i)]
    assert body.count(r'\label{eq:IV-21:')==6
    assert body.count(r'\egas{21.10.13}')==2
    def item(m):
        key=m[2] or m[3]
        if key=='21.10.13' and '命题' in m[0]:
            key+='-prop'
        return m[0]+r'\hypertarget{r78:'+key+'}{}'
    body=re.sub(r'(\\egap\{(21\.[\d.]+)\}|\\egas\{(21\.[\d.]+)\}\{[^{}]+\})',item,body)
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-21}
\markboth{第四章第四分册}{余维1循环的逆像与直像}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(293,298))+r"""}\par
\hypertarget{orig:IV4:293}{}
\subsection*{21.10\quad 余维1循环的逆像与直像（续）}
""" + body.replace(r'\hyperlink{new:IV-21-prop:21.10.13}',r'\hyperlink{r78:21.10.13-prop}').replace(r'\hyperlink{new:IV-21:21.10.',r'\hyperlink{r78:21.10.')
