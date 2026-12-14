"""IV 20.1.11–13. Pullback of meromorphic sections and analytification."""
from delta import apply
import re


def revise(book):
    return apply(book,'r133')


def reader(book):
    i=book.index(r'\egap{20.1.11}',book.index('% BEGIN section20-body.tex'))
    j=book.index('% 原印231／物理230',i)
    body=book[i:j]
    assert body.count(r'\tag{')==2 and body.count(r'\label{eq:IV:20.')==2
    assert body.count(r'\egas{')==2 and body.count(r'\egap{')==1
    body=re.sub(r'\\ega[ps]\{(20\.1\.1[123])\}(?:\{命题\}|\{注\})?',
                lambda m:m[0]+r'\hypertarget{r133:'+m[1]+'}{}',body)
    body=body.replace(r'\hyperlink{new:IV-20:20.1.12}',r'\hyperlink{r133:20.1.12}')
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-20}
\markboth{第四章第四分册}{亚纯截面的逆像}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(229,232))+r"""}\par
\hypertarget{orig:IV4:229}{}
\subsection*{20.1\quad 亚纯函数（续）}
""" + body
