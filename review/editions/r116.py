"""Chapter II, 4.1. Definition of projective bundles."""
import re

from delta import apply


def revise(book):
    return apply(book,'r116')


def reader(book):
    start=book.index(r'\section{射影丛。丰沛层}\hypertarget{heading:2:4}{}')
    stop=book.index(r'\subsection{从预概形到射影丛的态射}',start+1)
    body=book[start:stop].strip()
    body=re.sub(r'\\ega(?:par\{([\d.]+)\}|statement\{([\d.]+)\}\{[^{}]+\})',
                lambda m:m[0]+r'\hypertarget{r116:2:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{para:[013]:[\d.]+\}\{([\d.]+)\}',r'\1',body)
    return r"""\setcounter{chapter}{2}
\setcounter{section}{3}
\setcounter{subsection}{0}
\renewcommand{\B}{\mathscr B}
\markboth{第二章}{射影丛。丰沛层}
"""+body.replace(r'\hyperlink{para:2:',r'\hyperlink{r116:2:')+'\n'
