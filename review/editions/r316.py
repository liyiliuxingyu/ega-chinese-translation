"""Chapter II, 8.1.1 through 8.1.11. Blowing up ideals."""
import re

from delta import apply


def revise(book):
    return apply(book,'r316')


def reader(book):
    start=book.index(r'\section[爆破概形、投影锥与射影闭包]',book.index('% BEGIN text/ch2.tex'))
    stop=book.index(r'\subsection{分次环局部化的初步结果}',start+1)
    body=book[start:stop].strip()
    body=re.sub(r'\\ega(?:par\{([\d.]+)\}|statement\{([\d.]+)\}\{[^{}]+\})',
                lambda m:m[0]+r'\hypertarget{r316:2:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{para:[013]:[\d.]+\}\{([\d.]+)\}',r'\1',body)
    return r"""\setcounter{chapter}{2}
\setcounter{section}{7}
\setcounter{subsection}{0}
\renewcommand{\B}{\mathscr B}
\markboth{第二章}{爆破预概形}
"""+body.replace(r'\hyperlink{para:2:',r'\hyperlink{r316:2:')+'\n'
