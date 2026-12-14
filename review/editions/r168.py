"""Chapter II, 5.1.1 through 5.1.6. Quasi-affine morphisms."""
import re

from delta import apply


def revise(book):
    return apply(book,'r168')


def reader(book):
    start=book.index(r'\section{拟仿射态射；拟射影态射；固有态射；射影态射}')
    stop=book.index(r'\egastatement{5.1.7}{推论}',start+1)
    body=book[start:stop].strip()
    body=re.sub(r'\\ega(?:par\{([\d.]+)\}|statement\{([\d.]+)\}\{[^{}]+\})',
                lambda m:m[0]+r'\hypertarget{r168:2:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{para:[013]:[\d.]+\}\{([\d.]+)\}',r'\1',body)
    return r"""\setcounter{chapter}{2}
\setcounter{section}{4}

\renewcommand{\B}{\mathscr B}
\markboth{第二章}{拟仿射态射}
"""+body.replace(r'\hyperlink{para:2:',r'\hyperlink{r168:2:')+'\n'
