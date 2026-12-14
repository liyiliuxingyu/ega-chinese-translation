"""IV 16.2. The normal invariants and base change."""
from delta import apply
import re


def revise(book):
    return apply(book,'r189')


def reader(book):
    i=book.index(r'\subsection{浸入的法向不变量的函子性}')
    body=book[i:book.index(r'\subsection{预概形态射的基本微分不变量}',i)]
    assert body.count(r'\egas{')==5 and body.count(r'\egap{')==2
    assert body.count(r'\tag{')==9 and body.count(r'\begin{tikzcd}')==8
    body=body.replace(r'\subsection{浸入的法向不变量的函子性}\label{toc:iv4:4}',r'\subsection*{16.2\quad 浸入的法向不变量的函子性}')
    body=re.sub(r'\\ega(?:p\{(16\.2\.\d+)\}|s\{(16\.2\.\d+)\}\{[^{}]*\})',
                lambda m:m[0]+r'\hypertarget{r189:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:IV-16:(16\.2\.\d+)\}',lambda m:r'\hyperlink{r189:'+m[1]+'}',body)
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-16}
\markboth{第四章第四分册}{法向不变量的函子性}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(9,15))+r"""}\par
\hypertarget{orig:IV4:9}{}
""" + body
