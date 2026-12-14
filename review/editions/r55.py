"""Chapter III, 4.2. The ring on the infinitesimal neighbourhoods."""
import re
from delta import apply


def revise(book):
    return apply(book,'r55')


def reader(book):
    start=book.index(r'\subsection{特殊情形与变式}\hypertarget{heading:3:4.2}')
    stop=book.index(r'\subsection{Zariski 连通性定理}',start)
    body=book[start:stop].strip()
    body=re.sub(r'\\ega(?:par\{([\d.]+)\}|statement\{([\d.]+)\}\{[^{}]+\})',
                lambda m:m[0]+r'\hypertarget{r55:3:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{para:[012]:[\d.]+\}\{([\d.]+)\}',r'\1',body)
    assert body.count(r'\egastatement{')==3 and body.count(r'\egapar{')==1
    return r"""\setcounter{chapter}{3}
\setcounter{section}{4}
\setcounter{subsection}{1}
\renewcommand{\B}{\mathscr B}
\markboth{第三章\quad 凝聚层的上同调研究}{固有态射的基本定理及其应用}
\raggedbottom
\hypertarget{orig:III.1:129}{}
"""+body.replace(r'\hyperlink{para:3:',r'\hyperlink{r55:3:')+'\n'
