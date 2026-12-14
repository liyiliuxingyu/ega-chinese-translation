"""Chapter II, 2.5. Sheaf associated to a graded module."""
import re

from delta import apply


def revise(book):
    return apply(book,'r70')


def reader(book):
    start=book.index(r'\subsection{与一个分次模相伴的层}')
    stop=book.index(r'\subsection{与 \texorpdfstring{$\Proj(S)$}{Proj(S)} 上的层相伴的分次',start)
    body=book[start:stop].strip()
    body=re.sub(r'\\ega(?:par\{([\d.]+)\}|statement\{([\d.]+)\}\{[^{}]+\})',
                lambda m:m[0]+r'\hypertarget{r70:2:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{para:[013]:[\d.]+\}\{([\d.]+)\}',r'\1',body)
    return r"""\setcounter{chapter}{2}
\setcounter{section}{2}
\setcounter{subsection}{4}
\renewcommand{\B}{\mathscr B}
\markboth{第二章}{齐次素谱}
"""+body.replace(r'\hyperlink{para:2:',r'\hyperlink{r70:2:')+'\n'
