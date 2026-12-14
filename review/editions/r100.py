"""Chapter II, 3.4. Finiteness criteria for relative Proj."""
import re

from delta import apply


def revise(book):
    return apply(book,'r100')


def reader(book):
    start=book.index(r'\subsection{有限性条件}\hypertarget{heading:2:3.4}{}')
    stop=book.index(r'\subsection{',start+1)
    body=book[start:stop].strip()
    body=re.sub(r'\\ega(?:par\{([\d.]+)\}|statement\{([\d.]+)\}\{[^{}]+\})',
                lambda m:m[0]+r'\hypertarget{r100:2:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{para:[013]:[\d.]+\}\{([\d.]+)\}',r'\1',body)
    return r"""\setcounter{chapter}{2}
\setcounter{section}{3}
\setcounter{subsection}{3}
\renewcommand{\B}{\mathscr B}
\markboth{第二章}{分次代数层的齐次谱}
"""+body.replace(r'\hyperlink{para:2:',r'\hyperlink{r100:2:')+'\n'
