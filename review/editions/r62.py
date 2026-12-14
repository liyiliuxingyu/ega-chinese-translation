"""Chapter II, 2.3. Homogeneous prime spectrum."""
import re

from delta import apply


def revise(book):
    return apply(book,'r62')


def reader(book):
    start=book.index(r'\subsection{分次环的齐次素谱}')
    stop=book.index(r'\subsection{\texorpdfstring{$\Proj(S)$}{Proj(S)} 上的概形结构}',start)
    body=book[start:stop].strip()
    body=re.sub(r'\\ega(?:par\{([\d.]+)\}|statement\{([\d.]+)\}\{[^{}]+\})',
                lambda m:m[0]+r'\hypertarget{r62:2:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{para:[013]:[\d.]+\}\{([\d.]+)\}',r'\1',body)
    return r"""\setcounter{chapter}{2}
\setcounter{section}{2}
\setcounter{subsection}{2}
\renewcommand{\B}{\mathscr B}
\markboth{第二章}{齐次素谱}
"""+body.replace(r'\hyperlink{para:2:',r'\hyperlink{r62:2:')+'\n'
