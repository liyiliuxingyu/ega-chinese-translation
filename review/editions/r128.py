"""Chapter II, 4.3. The Segre morphism."""
import re

from delta import apply


def revise(book):
    return apply(book,'r128')


def reader(book):
    start=book.index(r'\subsection{Segre 态射}')
    stop=book.index(r'\subsection{到射影丛的浸入。甚丰沛层}',start+1)
    body=book[start:stop].strip()
    body=re.sub(r'\\ega(?:par\{([\d.]+)\}|statement\{([\d.]+)\}\{[^{}]+\})',
                lambda m:m[0]+r'\hypertarget{r128:2:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{para:[013]:[\d.]+\}\{([\d.]+)\}',r'\1',body)
    return r"""\setcounter{chapter}{2}
\setcounter{section}{4}
\setcounter{subsection}{2}
\renewcommand{\B}{\mathscr B}
\markboth{第二章}{射影丛。丰沛层}
"""+body.replace(r'\hyperlink{para:2:',r'\hyperlink{r128:2:')+'\n'
