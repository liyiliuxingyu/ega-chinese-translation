"""Chapter II, 1.7. Vector bundles associated with sheaves."""
import re

from delta import apply


def revise(book):
    return apply(book,'r53')


def reader(book):
    start=book.index(r'\subsection{与一个模层相伴的向量丛}')
    stop=book.index(r'\section{齐次素谱}',start)
    body=book[start:stop].strip()
    body=re.sub(r'\\ega(?:par\{([\d.]+)\}|statement\{([\d.]+)\}\{[^{}]+\})',
                lambda m:m[0]+r'\hypertarget{r53:2:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{para:[013]:[\d.]+\}\{([\d.]+)\}',r'\1',body)
    return r"""\setcounter{chapter}{2}
\setcounter{section}{1}
\setcounter{subsection}{6}
\renewcommand{\B}{\mathscr B}
\markboth{第二章}{与一个模层相伴的向量丛}
"""+body.replace(r'\hyperlink{para:2:',r'\hyperlink{r53:2:')+'\n'
