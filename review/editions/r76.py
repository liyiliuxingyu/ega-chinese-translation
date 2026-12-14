"""Chapter II, 2.7. Finiteness conditions."""
import re

from delta import apply


def revise(book):
    return apply(book,'r76')


def reader(book):
    start=book.index(r'\subsection{有限性条件}')
    stop=book.index(r'\subsection{函子性}',start)
    body=book[start:stop].strip()
    body=re.sub(r'\\ega(?:par\{([\d.]+)\}|statement\{([\d.]+)\}\{[^{}]+\})',
                lambda m:m[0]+r'\hypertarget{r76:2:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{para:[013]:[\d.]+\}\{([\d.]+)\}',r'\1',body)
    return r"""\setcounter{chapter}{2}
\setcounter{section}{2}
\setcounter{subsection}{6}
\renewcommand{\B}{\mathscr B}
\markboth{第二章}{齐次素谱}
"""+body.replace(r'\hyperlink{para:2:',r'\hyperlink{r76:2:')+'\n'
