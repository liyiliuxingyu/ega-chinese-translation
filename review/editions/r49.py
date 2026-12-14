"""Chapter II, 1.4 to 1.6. Affine morphisms and change of base."""
import re

from delta import apply


def revise(book):
    return apply(book,'r49')


def reader(book):
    start=book.index(r'\subsection{在 \texorpdfstring{$S$}{S} 之上仿射的预概形上的拟凝聚层}')
    stop=book.index(r'\subsection{与一个模层相伴的向量丛}',start)
    body=book[start:stop].strip()
    body=re.sub(r'\\ega(?:par\{([\d.]+)\}|statement\{([\d.]+)\}\{[^{}]+\})',
                lambda m:m[0]+r'\hypertarget{r49:2:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{para:[013]:[\d.]+\}\{([\d.]+)\}',r'\1',body)
    return r"""\setcounter{chapter}{2}
\setcounter{section}{1}
\setcounter{subsection}{3}
\renewcommand{\B}{\mathscr B}
\markboth{第二章}{仿射态射}
"""+body.replace(r'\hyperlink{para:2:',r'\hyperlink{r49:2:')+'\n'
