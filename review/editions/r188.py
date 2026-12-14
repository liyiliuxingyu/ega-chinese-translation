"""Chapter II, 5.4.1 through 5.4.5. Proper morphisms."""
import re

from delta import apply


def revise(book):
    return apply(book,'r188')


def reader(book):
    start=book.index(r'\subsection{固有态射与普遍闭态射}')
    stop=book.index(r'\egastatement{5.4.6}{推论}',start+1)
    body=book[start:stop].strip().replace(r'\src{100--103}',r'\src{100--102}')
    body=re.sub(r'\\ega(?:par\{([\d.]+)\}|statement\{([\d.]+)\}\{[^{}]+\})',
                lambda m:m[0]+r'\hypertarget{r188:2:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{para:[013]:[\d.]+\}\{([\d.]+)\}',r'\1',body)
    return r"""\setcounter{chapter}{2}
\setcounter{section}{5}
\setcounter{subsection}{3}
\renewcommand{\B}{\mathscr B}
\markboth{第二章}{固有态射与普遍闭态射}
"""+body.replace(r'\hyperlink{para:2:',r'\hyperlink{r188:2:')+'\n'
