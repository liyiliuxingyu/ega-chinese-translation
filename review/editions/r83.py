"""Chapter III, 4.7 and 4.8. Ampleness and finite formal morphisms."""
import re
from delta import apply


def revise(book):
    return apply(book,'r83')


def reader(book):
    start=book.index(r'\hypertarget{orig:III.1:145}{}')
    stop=book.index(r'% ---- END c3_s04e.tex ----',start)
    body=book[start:stop].strip()
    body=re.sub(r'\\egastatement\{([\d.]+)\}\{[^{}]+\}',
                lambda m:m[0]+r'\hypertarget{r83:3:'+m[1]+'}{}',body)
    body=re.sub(r'\\hyperlink\{para:[012]:[\d.]+\}\{([\d.]+)\}',r'\1',body)
    body=body.replace(r'\hyperref[eq:1:10.10.2.3]{10.10.2.3}', '10.10.2.3')
    assert body.count(r'\egastatement{')==12 and body.count(r'\begin{tikzcd}')==2
    return r"""\setcounter{chapter}{3}
\setcounter{section}{4}
\setcounter{subsection}{6}
\markboth{第三章\quad 凝聚层的上同调研究}{固有态射的基本定理及其应用}
\raggedbottom
"""+body.replace(r'\hyperlink{para:3:',r'\hyperlink{r83:3:')+'\n'
