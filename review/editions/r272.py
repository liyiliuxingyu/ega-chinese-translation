"""Chapter II, 6.7.1 to 6.7.3. Chevalley theorem."""
import re

from delta import apply


def revise(book):
    return apply(book,'r272')


def reader(book):
    start=book.index(r'\subsection{Chevalley 定理}',book.index('% BEGIN text/ch2.tex'))
    stop=book.index(r'\section{赋值判别准则}',start+1)
    body=book[start:stop].strip()
    body=re.sub(r'\\ega(?:par\{([\d.]+)\}|statement\{([\d.]+)\}\{[^{}]+\})',
                lambda m:m[0]+r'\hypertarget{r272:2:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{para:[013]:[\d.]+\}\{([\d.]+)\}',r'\1',body)
    return r"""\setcounter{chapter}{2}
\setcounter{section}{6}
\setcounter{subsection}{6}
\renewcommand{\B}{\mathscr B}
\markboth{第二章}{Chevalley 定理}
"""+body.replace(r'\hyperlink{para:2:',r'\hyperlink{r272:2:')+'\n'
