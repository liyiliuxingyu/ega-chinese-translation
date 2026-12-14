"""IV 20.4.6–10. Extending a rational map with prescribed values."""
from delta import apply
import re


def revise(book):
    return apply(book,'r165')


def reader(book):
    i=book.index('下面给出有理映射在一点有定义的',book.index('% BEGIN section20-body.tex'))
    body=book[i:book.index(r'\egas{20.4.11}',i)]
    assert body.count(r'\egas{')==5 and body.count(r'\begin{tikzcd}')==2
    body=re.sub(r'\\egas\{(20\.4\.(?:[6-9]|10))\}\{[^{}]*\}',
                lambda m:m[0]+r'\hypertarget{r165:'+m[1]+'}{}',body)
    body=body.replace(r'\hyperlink{new:IV-20:20.4.',r'\hyperlink{r165:20.4.')
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-20}
\markboth{第四章第四分册}{有理映射的赋值判据}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(246,250))+r"""}\par
\hypertarget{orig:IV4:246}{}
\subsection*{20.4\quad 有理函数的定义域的性质（续）}
""" + body
