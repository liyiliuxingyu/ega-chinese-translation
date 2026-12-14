"""IV 16.4.1–6. Principal parts, maps on differentials and base change."""
from delta import apply
import re


def revise(book):
    return apply(book,'r197')


def reader(book):
    i=book.index(r'\subsection{微分不变量的函子性}')
    body=book[i:book.index(r'\egap{16.4.7}',i)]+r'\endgroup'
    assert body.count(r'\egas{')==2 and body.count(r'\egap{')==4
    assert body.count(r'\tag{')==12 and body.count(r'\begin{tikzcd}')==11
    body=body.replace(r'\subsection{微分不变量的函子性}\label{toc:iv4:6}',r'\subsection*{16.4\quad 微分不变量的函子性}')
    body=re.sub(r'\\ega(?:p\{(16\.4\.\d+)\}|s\{(16\.4\.\d+)\}\{[^{}]*\})',
                lambda m:m[0]+r'\hypertarget{r197:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:IV-16:(16\.4\.\d+)\}',lambda m:r'\hyperlink{r197:'+m[1]+'}',body)
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-16}
\markboth{第四章第四分册}{微分不变量的函子性}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(16,20))+r"""}\par
\hypertarget{orig:IV4:16}{}
""" + body
