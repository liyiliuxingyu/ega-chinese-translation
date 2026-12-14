"""IV 20.4.1–5. Graphs, schematic closure, domains and universal openness."""
from delta import apply
import re


def revise(book):
    return apply(book,'r161')


def reader(book):
    i=book.index(r'\egap{20.4.1}',book.index('% BEGIN section20-body.tex'))
    body=book[i:book.index('下面给出有理映射在一点有定义的赋值判据',i)]
    assert body.count(r'\egap{')==3 and body.count(r'\egas{')==2
    assert body.count(r'\begin{tikzcd}')==1
    body=re.sub(r'\\ega(?:p\{(20\.4\.[123])\}|s\{(20\.4\.[45])\}\{命题\})',
                lambda m:m[0]+r'\hypertarget{r161:'+(m[1] or m[2])+'}{}',body)
    body=body.replace(r'\hyperlink{new:IV-20:20.4.',r'\hyperlink{r161:20.4.')
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-20}
\markboth{第四章第四分册}{有理函数的定义域的性质}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(244,247))+r"""}\par
\hypertarget{orig:IV4:244}{}
\subsection*{20.4\quad 有理函数的定义域的性质}
""" + body
