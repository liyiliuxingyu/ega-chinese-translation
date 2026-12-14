"""Chapter III, 4.6. Formal and ordinary morphisms."""
import re
from delta import apply


def revise(book):
    return apply(book,'r79')


def reader(book):
    start=book.index(r'\subsection{形式态射与通常态射之间的关系}\hypertarget{heading:3:4.6}')
    stop=book.index(r'% ---- END c3_s04d.tex ----',start)
    body=book[start:stop].strip()
    body=re.sub(r'\\egastatement\{([\d.]+)\}\{[^{}]+\}',
                lambda m:m[0]+r'\hypertarget{r79:3:'+m[1]+'}{}',body)
    body=re.sub(r'\\hyperlink\{para:[012]:[\d.]+\}\{([\d.]+)\}',r'\1',body)
    body=body.replace(r'\hyperref[eq:3:4.2.1.1]{4.2.1.1}', '4.2.1.1')
    body=body.replace(r'\hyperlink{errata:III:4.6.6}{作者勘误清单二 A}', '作者勘误清单二 A')
    assert body.count(r'\egastatement{')==9 and body.count(r'\begin{tikzcd}')==2
    return r"""\setcounter{chapter}{3}
\setcounter{section}{4}
\setcounter{subsection}{5}
\markboth{第三章\quad 凝聚层的上同调研究}{固有态射的基本定理及其应用}
\raggedbottom
\hypertarget{orig:III.1:139}{}
"""+body.replace(r'\hyperlink{para:3:',r'\hyperlink{r79:3:')+'\n'
