"""Chapter II, 8.5.1 through 8.6.4. Functoriality and punctured cones."""
import re

from delta import apply


def revise(book):
    return apply(book,'r332')


def reader(book):
    start=book.index(r'\subsection{函子性质}',book.index('% BEGIN text/ch2.tex'))
    stop=book.index(r'\subsection{投影锥的爆破}',start+1)
    body=book[start:stop].strip()
    body=re.sub(r'\\ega(?:par\{([\d.]+)\}|statement\{([\d.]+)\}\{[^{}]+\})',
                lambda m:m[0]+r'\hypertarget{r332:2:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{para:[013]:[\d.]+\}\{([\d.]+)\}',r'\1',body)
    return r"""\setcounter{chapter}{2}
\setcounter{section}{8}
\setcounter{subsection}{4}
\renewcommand{\B}{\mathscr B}
\markboth{第二章}{函子性质与去顶点锥的典范同构}
"""+body.replace(r'\hyperlink{para:2:',r'\hyperlink{r332:2:')+'\n'
