"""Chapter III, 3.1 and 3.2, with the correction listed in III.2."""
import re
from delta import apply


def revise(book):
    return apply(book,'r127')


def reader(book):
    a=book.index(r'\section{固有态射的有限性定理}\hypertarget{heading:3:3}')
    b=book.index(r'\subsection{有限性定理的推广（通常概形）}',a)
    body=book[a:b].strip()
    assert body.count(r'\egastatement{')==7
    body=re.sub(r'\\egastatement\{([\d.]+)\}\{[^{}]+\}',
                lambda m:m[0]+r'\hypertarget{r127:3:'+m[1]+'}{}',body)
    body=re.sub(r'\\hyperlink\{para:[012]:[\d.]+\}\{([\d.]+)\}',r'\1',body)
    return r"""\raggedbottom
\setcounter{chapter}{3}
\setcounter{section}{2}
\markboth{第三章　凝聚层的上同调研究}{固有态射的有限性定理}
\interfootnotelinepenalty=10000
\hypertarget{orig:III.1:115}{}
"""+body.replace(r'\hyperlink{para:3:',r'\hyperlink{r127:3:')+'\n'
