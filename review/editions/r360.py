"""Chapter II, 8.13.1 through 8.13.4. Projective closures of subsheaves and closed subschemes."""
import re

from delta import apply


def revise(book):
    return apply(book,'r360')


def reader(book):
    start=book.index(r'\subsection{子层与闭子概形的射影闭包}',book.index('% BEGIN text/ch2.tex'))
    stop=book.index(r'\subsection{',start+1)
    body=book[start:stop].strip()
    body=re.sub(r'\\ega(?:par\{([\d.]+)\}|statement\{([\d.]+)\}\{[^{}]+\})',
                lambda m:m[0]+r'\hypertarget{r360:2:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{para:[013]:[\d.]+\}\{([\d.]+)\}',r'\1',body)
    return r"""\setcounter{chapter}{2}
\setcounter{section}{8}
\setcounter{subsection}{12}
\renewcommand{\B}{\mathscr B}
\markboth{第二章}{子层与闭子概形的射影闭包}
"""+body.replace(r'\hyperlink{para:2:',r'\hyperlink{r360:2:')+'\n'
