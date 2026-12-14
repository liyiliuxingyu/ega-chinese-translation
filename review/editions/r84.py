"""Chapter II, 2.9. Closed subschemes of Proj(S)."""
import re

from delta import apply


def revise(book):
    return apply(book,'r84')


def reader(book):
    start=book.index(r'\subsection{概形 \texorpdfstring{$\Proj(S)$}{Proj(S)} 的闭子概形}')
    stop=book.index(r'\section{分次代数层的齐次谱}',start)
    body=book[start:stop].strip()
    body=re.sub(r'\\ega(?:par\{([\d.]+)\}|statement\{([\d.]+)\}\{[^{}]+\})',
                lambda m:m[0]+r'\hypertarget{r84:2:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{para:[013]:[\d.]+\}\{([\d.]+)\}',r'\1',body)
    return r"""\setcounter{chapter}{2}
\setcounter{section}{2}
\setcounter{subsection}{8}
\renewcommand{\B}{\mathscr B}
\markboth{第二章}{齐次素谱}
"""+body.replace(r'\hyperlink{para:2:',r'\hyperlink{r84:2:')+'\n'
