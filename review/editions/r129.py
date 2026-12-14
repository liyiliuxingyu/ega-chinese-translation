"""IV 20.0 and 20.1.1–10. Denominators, domains of definition, regular sections."""
import re
from delta import apply


def revise(book):
    return apply(book,'r129')


def reader(book):
    i=book.index(r'\section{亚纯函数与伪态射}\label{toc:iv4:55}')
    body=book[i:book.index(r'\egap{20.1.11}',i)]
    assert body.count(r'\egap{')+body.count(r'\egas{')==11
    assert body.count(r'\tag{')==5
    assert body.count(r'\label{eq:IV:20.')==5
    def mark(m):
        return m[0]+r'\hypertarget{r129:'+m[1]+'}{}'
    body=re.sub(r'\\ega[ps]\{(20\.1\.[\d.]+)\}(?:\{命题\})?',mark,body)
    body=body.replace(r'\hyperlink{new:IV-20:20.1.',r'\hyperlink{r129:20.1.')
    a=book.index(r'\hypertarget{r41:regular}{}')
    notes=book[a:book.index(r'\Corr{49}',a)].strip()
    assert notes.count(r'\hypertarget{r41:stalk}')==1
    return r"""\setcounter{chapter}{4}
\setcounter{section}{19}
\renewcommand{\newscope}{IV-20}
\markboth{第四章第四分册}{亚纯函数与伪态射}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(225,230))+r"""}\par
\hypertarget{orig:IV4:225}{}
""" + body+r"""
\clearpage
\noindent\textbf{附录\quad 清单三 B 第 48 项下的译者校记}\par\smallskip
\noindent """+notes
