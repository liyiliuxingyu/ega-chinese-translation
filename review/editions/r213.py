"""IV 16.5.1–13. Derivations, tangent sheaves and bundles."""
from delta import apply
import re


def revise(book):
    return apply(book,'r213')


def reader(book):
    i=book.index(r'\subsection{相对切层与切丛。导子}')
    body=book[i:book.index(r'\egap{16.5.14}',i)]
    assert body.count(r'\egas{')==5 and body.count(r'\egap{')==8
    assert body.count(r'\tag{')==17
    body=body[body.index(r'\begingroup'):]
    body=re.sub(r'\\ega[ps]\{(16\.5\.\d+)\}(?:\{[^{}]*\})?',lambda m:m[0]+r'\hypertarget{r213:'+m[1]+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:IV-16:(16\.5\.\d+)\}',lambda m:r'\hyperlink{r213:'+m[1]+'}',body)
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-16}
\markboth{第四章第四分册}{相对切层与切丛。导子}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(27,32))+r"""}\par
\hypertarget{orig:IV4:27}{}
\subsection*{16.5\quad 相对切层与切丛。导子}
""" + body + r'\endgroup'
