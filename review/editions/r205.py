"""IV 16.4.14–24. Localization, transitivity, immersions and products."""
from delta import apply
import re


def revise(book):
    return apply(book,'r205')


def reader(book):
    i=book.index(r'\egas{16.4.14}')
    body=book[i:book.index('% EGAIV.4.pdf 物理26／原印27',i)]
    assert body.count(r'\egas{')==11 and body.count(r'\tag{')==11
    assert body.count(r'\begin{tikzcd}')==5
    body=re.sub(r'\\egas\{(16\.4\.\d+)\}\{[^{}]*\}',lambda m:m[0]+r'\hypertarget{r205:'+m[1]+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:IV-16:(16\.4\.(?:1[4-9]|2[0-4]))\}',lambda m:r'\hyperlink{r205:'+m[1]+'}',body)
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-16}
\markboth{第四章第四分册}{主部层的局部化、浸入与积}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(22,28))+r"""}\par
\hypertarget{orig:IV4:22}{}
\subsection*{16.4\quad 微分不变量的函子性（续）}
""" + body
