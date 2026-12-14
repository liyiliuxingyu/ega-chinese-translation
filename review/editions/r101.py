"""IV 21.13.9. Examples and conductor."""
import re
from delta import apply

def revise(book):
    return apply(book,'r101')

def reader(book):
    i=book.index(r'\begingroup',book.index('% BEGIN section21-13d-body.tex'))
    body=book[i:book.index('% END section21-13d-body.tex',i)]
    assert body.count(r'\label{eq:IV:')==1
    assert body.count(r'\begin{proof}')==0
    assert body.count(r'\egas{21.13.')+body.count(r'\egap{21.13.')==1
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-21}
\markboth{第四章第四分册}{旁析因环的例与导子}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(317,320))+r"""}\par
\hypertarget{orig:IV4:317}{}
\subsection*{21.13\quad 旁析因偶与旁析因局部环（续）}
""" + body
