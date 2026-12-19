"""Chapter II, 8.7.1 through 8.7.8. Blowing up projecting cones."""
import re

from delta import apply


def revise(book):
    return apply(book,'r336')


def reader(book):
    start=book.index(r'\subsection{投影锥的爆破}',book.index('% BEGIN text/ch2.tex'))
    stop=book.index(r'\subsection{丰沛层与收缩}',start+1)
    body=book[start:stop].strip()
    body=re.sub(r'\\ega(?:par\{([\d.]+)\}|statement\{([\d.]+)\}\{[^{}]+\})',
                lambda m:m[0]+r'\hypertarget{r336:2:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{para:[013]:[\d.]+\}\{([\d.]+)\}',r'\1',body)
    return r"""\setcounter{chapter}{2}
\setcounter{section}{8}
\setcounter{subsection}{6}
\renewcommand{\B}{\mathscr B}
\markboth{第二章}{投影锥的爆破}
"""+body.replace(r'\hyperlink{para:2:',r'\hyperlink{r336:2:')+'\n'
