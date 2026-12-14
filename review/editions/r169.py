"""IV 20.4.11–12 and 20.5.1–4. Depth, domains and relative pseudo-morphisms."""
from delta import apply
import re


def revise(book):
    return apply(book,'r169')


def reader(book):
    i=book.index(r'\egas{20.4.11}',book.index('% BEGIN section20-body.tex'))
    body=book[i:book.index(r'\egap{20.5.5}',i)]
    assert body.count(r'\egas{')==3 and body.count(r'\egap{')==3
    assert body.count(r'\tag{')==1
    body=body.replace(r'\subsection{相对伪态射}\label{toc:iv4:61}',r'\subsection*{20.5\quad 相对伪态射}')
    body=re.sub(r'\\ega(?:p\{(20\.5\.[124])\}|s\{(20\.(?:4\.1[12]|5\.3))\}\{[^{}]*\})',
                lambda m:m[0]+r'\hypertarget{r169:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:IV-20:(20\.(?:4\.1[12]|5\.[1-4]))\}',lambda m:r'\hyperlink{r169:'+m[1]+'}',body)
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-20}
\markboth{第四章第四分册}{定义域的余维与相对伪态射}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(249,251))+r"""}\par
\hypertarget{orig:IV4:249}{}
\subsection*{20.4\quad 有理函数的定义域的性质（续）}
""" + body + r'\endgroup'
