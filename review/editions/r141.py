"""IV 20.2.11–16. Meromorphic and rational functions. Denominator ideals."""
from delta import apply
import re


def revise(book):
    return apply(book,'r141')


def reader(book):
    i=book.index(r'\egas{20.2.11}',book.index('% BEGIN section20-body.tex'))
    body=book[i:book.index('% EGA IV.4，物理236–243',i)]
    assert body.count(r'\tag{')==1 and body.count(r'\label{eq:IV:20.')==1
    assert body.count(r'\egas{')==5 and body.count(r'\egap{')==1
    assert all(body.count(r'\hyperlink{err3b:'+str(n)+'}')==1 for n in [49,50])
    body=re.sub(r'\\ega[ps]\{(20\.2\.1[1-6])\}(?:\{命题\}|\{注记\}|\{推论\})?',
                lambda m:m[0]+r'\hypertarget{r141:'+m[1]+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:IV-20:(20\.2\.1[1-6])\}',lambda m:r'\hyperlink{r141:'+m[1]+'}',body)
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-20}
\markboth{第四章第四分册}{伪函数与分母理想}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(234,238))+r"""}\par
\hypertarget{orig:IV4:234}{}
\subsection*{20.2\quad 伪态射与伪函数（续）}
""" + body
