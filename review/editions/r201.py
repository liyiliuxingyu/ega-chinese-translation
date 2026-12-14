"""IV 16.4.7–13. Vector bundles, sections and the fibre of principal parts."""
from delta import apply
import re


def revise(book):
    return apply(book,'r201')


def reader(book):
    i=book.index(r'\egap{16.4.7}')
    body=book[i:book.index('% 物理21／原印22，下一项',i)]
    assert body.count(r'\egas{')==7 and body.count(r'\egap{')==1
    assert body.count(r'\tag{')==11 and body.count(r'\begin{tikzcd}')==6
    body=re.sub(r'\\ega(?:p\{(16\.4\.7)\}|s\{(16\.4\.[\d.]+)\}\{[^{}]*\})',
                lambda m:m[0]+r'\hypertarget{r201:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:IV-16:(16\.4\.(?:[789]|1[0-3]))\}',lambda m:r'\hyperlink{r201:'+m[1]+'}',body)
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-16}
\markboth{第四章第四分册}{向量丛和截面的主部}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(19,23))+r"""}\par
\hypertarget{orig:IV4:19}{}
\subsection*{16.4\quad 微分不变量的函子性（续）}
\begingroup
""" + body
