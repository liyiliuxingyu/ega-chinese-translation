"""IV 20.6.5–9. Fiberwise regularity and pullbacks."""
from delta import apply
import re


def revise(book):
    return apply(book,'r181')


def reader(book):
    i=book.index(r'\egas{20.6.5}',book.index('% BEGIN section20-body.tex'))
    body=book[i:book.index('% END section20-body.tex',i)]
    assert body.count(r'\egas{')==3 and body.count(r'\egap{')==2
    assert body.count(r'\tag{')==3
    body=re.sub(r'\\ega(?:p\{(20\.6\.[79])\}|s\{(20\.6\.[568])\}\{[^{}]*\})',
                lambda m:m[0]+r'\hypertarget{r181:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:IV-20:(20\.6\.[5-9])\}',lambda m:r'\hyperlink{r181:'+m[1]+'}',body)
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-20}
\markboth{第四章第四分册}{相对正则性与逆像}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in (253,254,255))+r"""}\par
\hypertarget{orig:IV4:253}{}
\subsection*{20.6\quad 相对亚纯函数（续）}
""" + body
