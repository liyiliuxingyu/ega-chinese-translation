"""Chapter II, 3.3. Graded modules associated to sheaves on Proj."""
import re

from delta import apply


def revise(book):
    return apply(book,'r96')


def reader(book):
    start=book.index(r'\subsection{与 \texorpdfstring{$\Proj(\SSS)$}{Proj(S)} 上的层相伴的分次 \texorpdfstring{$\SSS$}{S}-模}')
    stop=book.index(r'\subsection{有限性条件}',start)
    body=book[start:stop].strip()
    body=re.sub(r'\\ega(?:par\{([\d.]+)\}|statement\{([\d.]+)\}\{[^{}]+\})',
                lambda m:m[0]+r'\hypertarget{r96:2:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{para:[013]:[\d.]+\}\{([\d.]+)\}',r'\1',body)
    return r"""\setcounter{chapter}{2}
\setcounter{section}{3}
\setcounter{subsection}{2}
\renewcommand{\B}{\mathscr B}
\markboth{第二章}{分次代数层的齐次谱}
"""+body.replace(r'\hyperlink{para:2:',r'\hyperlink{r96:2:')+'\n'
