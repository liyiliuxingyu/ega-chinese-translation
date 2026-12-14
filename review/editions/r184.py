"""Chapter II, 5.3.1 through 5.3.6. Quasi-projective morphisms."""
import re

from delta import apply


def revise(book):
    return apply(book,'r184')


def reader(book):
    start=book.index(r'\subsection{拟射影态射}')
    stop=book.index(r'\subsection{固有态射与普遍闭态射}',start+1)
    body=book[start:stop].strip()
    body=re.sub(r'\\ega(?:par\{([\d.]+)\}|statement\{([\d.]+)\}\{[^{}]+\})',
                lambda m:m[0]+r'\hypertarget{r184:2:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{para:[013]:[\d.]+\}\{([\d.]+)\}',r'\1',body)
    return r"""\setcounter{chapter}{2}
\setcounter{section}{5}
\setcounter{subsection}{2}
\renewcommand{\B}{\mathscr B}
\markboth{第二章}{拟射影态射}
"""+body.replace(r'\hyperlink{para:2:',r'\hyperlink{r184:2:')+'\n'
