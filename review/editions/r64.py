"""Chapter III, 4.3. Zariski connectedness, with the two author corrections."""
import re
from delta import apply


def revise(book):
    return apply(book,'r64')


def reader(book):
    start=book.index(r'\subsection{Zariski 连通性定理}\hypertarget{heading:3:4.3}')
    stop=book.index('% ---- END c3_s04b.tex ----',start)
    body=book[start:stop].strip()
    body=re.sub(r'\\egastatement\{([\d.]+)\}\{[^{}]+\}',
                lambda m:m[0]+r'\hypertarget{r64:3:'+m[1]+'}{}',body)
    body=re.sub(r'\\hyperlink\{para:[012]:[\d.]+\}\{([\d.]+)\}',r'\1',body)
    assert body.count(r'\egastatement{')==13
    return r"""\setcounter{chapter}{3}
\setcounter{section}{4}
\setcounter{subsection}{2}
\markboth{第三章\quad 凝聚层的上同调研究}{固有态射的基本定理及其应用}
\raggedbottom
\hypertarget{orig:III.1:130}{}
"""+body.replace(r'\hyperlink{para:3:',r'\hyperlink{r64:3:')+'\n'
