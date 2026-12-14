"""Chapter III, 4.5. Completions of modules of homomorphisms."""
import re
from delta import apply


def revise(book):
    return apply(book,'r72')


def reader(book):
    start=book.index(r'\subsection{同态模的完备化}\hypertarget{heading:3:4.5}')
    stop=book.index(r'% ---- END c3_s04c.tex ----',start)
    body=book[start:stop].strip()
    body=re.sub(r'\\egastatement\{([\d.]+)\}\{[^{}]+\}',
                lambda m:m[0]+r'\hypertarget{r72:3:'+m[1]+'}{}',body)
    body=re.sub(r'\\hyperlink\{para:[012]:[\d.]+\}\{([\d.]+)\}',r'\1',body)
    assert body.count(r'\egastatement{')==3
    return r"""\setcounter{chapter}{3}
\setcounter{section}{4}
\setcounter{subsection}{4}
\markboth{第三章\quad 凝聚层的上同调研究}{固有态射的基本定理及其应用}
\raggedbottom
\hypertarget{orig:III.1:138}{}
"""+body.replace(r'\hyperlink{para:3:',r'\hyperlink{r72:3:')+'\n'
