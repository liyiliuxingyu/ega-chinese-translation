"""Chapter II, 8.12.1 through 8.12.10. Quasi-coherent sheaves on projecting cones."""
import re

from delta import apply


def revise(book):
    return apply(book,'r356')


def reader(book):
    start=book.index(r'\subsection{投影锥上的拟凝聚层}',book.index('% BEGIN text/ch2.tex'))
    stop=book.index(r'\subsection{子层与闭子概形的射影闭包}',start+1)
    body=book[start:stop].strip()
    body=re.sub(r'\\ega(?:par\{([\d.]+)\}|statement\{([\d.]+)\}\{[^{}]+\})',
                lambda m:m[0]+r'\hypertarget{r356:2:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{para:[013]:[\d.]+\}\{([\d.]+)\}',r'\1',body)
    return r"""\setcounter{chapter}{2}
\setcounter{section}{8}
\setcounter{subsection}{11}
\renewcommand{\B}{\mathscr B}
\markboth{第二章}{投影锥上的拟凝聚层}
"""+body.replace(r'\hyperlink{para:2:',r'\hyperlink{r356:2:')+'\n'
