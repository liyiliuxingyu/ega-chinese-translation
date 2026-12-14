"""Chapter II, 3.1. Homogeneous spectrum of a quasi-coherent graded algebra."""
import re

from delta import apply


def revise(book):
    return apply(book,'r88')


def reader(book):
    start=book.index(r'\section{分次代数层的齐次谱}')
    stop=book.index(r'\subsection{与分次 \texorpdfstring{$\SSS$}{S}-模相伴的 \texorpdfstring{$\Proj(\SSS)$}{Proj(S)} 上的层}',start)
    body=book[start:stop].strip()
    body=re.sub(r'\\ega(?:par\{([\d.]+)\}|statement\{([\d.]+)\}\{[^{}]+\})',
                lambda m:m[0]+r'\hypertarget{r88:2:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{para:[013]:[\d.]+\}\{([\d.]+)\}',r'\1',body)
    return r"""\setcounter{chapter}{2}
\setcounter{section}{2}
\setcounter{subsection}{0}
\renewcommand{\B}{\mathscr B}
\markboth{第二章}{分次代数层的齐次谱}
"""+body.replace(r'\hyperlink{para:2:',r'\hyperlink{r88:2:')+'\n'
