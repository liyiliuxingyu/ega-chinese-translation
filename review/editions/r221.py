"""IV 16.6. Exterior powers and exterior differentiation."""
from delta import apply
import re


def revise(book):
    return apply(book,'r221')


def reader(book):
    i=book.index(r'\egap{16.6.1}')
    body=book[i:book.index(r'\subsection{\texorpdfstring{主部层',i)]
    assert body.count(r'\egas{')==3 and body.count(r'\egap{')==2
    assert body.count(r'\tag{')==9
    body=re.sub(r'\\ega[ps]\{(16\.6\.\d+)\}(?:\{[^{}]*\})?',lambda m:m[0]+r'\hypertarget{r221:'+m[1]+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:IV-16:(16\.6\.\d+)\}',lambda m:r'\hyperlink{r221:'+m[1]+'}',body)
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-16}
\markboth{第四章第四分册}{$p$ 次微分层与外微分}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(34,37))+r"""}\par
\hypertarget{orig:IV4:34}{}
\subsection*{16.6\quad $p$ 次微分层与外微分}
""" + body
