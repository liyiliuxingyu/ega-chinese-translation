"""Chapter III, 4.1. The comparison theorem and its affine form."""
import re
from delta import apply


def revise(book):
    return apply(book,'r59')


def reader(book):
    start=book.index(r'\hypertarget{orig:III.1:122}{}')
    stop=book.index('% ---- END c3_s04a.tex ----',start)
    body=book[start:stop].strip()
    body=re.sub(r'\\ega(?:par\{([\d.]+)\}|statement\{([\d.]+)\}\{[^{}]+\})',
                lambda m:m[0]+r'\hypertarget{r59:3:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{para:[012]:[\d.]+\}\{([\d.]+)\}',r'\1',body)
    assert body.count(r'\egastatement{')+body.count(r'\egapar{')==17
    assert body.count(r'\begin{tikzcd}')==9 and body.count(r'\tag{')==28
    return r"""\setcounter{chapter}{3}
\setcounter{section}{3}
\markboth{第三章\quad 凝聚层的上同调研究}{固有态射的基本定理及其应用}
\raggedbottom
"""+body.replace(r'\hyperlink{para:3:',r'\hyperlink{r59:3:')+'\n'
