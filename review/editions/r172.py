"""Chapter II, 5.1.7 through 5.1.12. Quasi-affine morphisms."""
import re

from delta import apply


def revise(book):
    return apply(book,'r172')


def reader(book):
    start=book.index(r'\egastatement{5.1.7}{推论}')
    stop=book.index(r'\subsection{Serre 判别准则}',start+1)
    body=r'\src{96}'+'\n'+book[start:stop].strip()
    body=re.sub(r'\\ega(?:par\{([\d.]+)\}|statement\{([\d.]+)\}\{[^{}]+\})',
                lambda m:m[0]+r'\hypertarget{r172:2:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{para:[013]:[\d.]+\}\{([\d.]+)\}',r'\1',body)
    return r"""\setcounter{chapter}{2}
\setcounter{section}{5}
\setcounter{subsection}{1}
\renewcommand{\B}{\mathscr B}
\markboth{第二章}{拟仿射态射}
"""+body.replace(r'\hyperlink{para:2:',r'\hyperlink{r172:2:')+'\n'
