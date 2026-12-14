"""Chapter II, 3.6 and 3.7. Closed subschemes and morphisms into relative Proj."""
import re

from delta import apply


def revise(book):
    return apply(book,'r108')


def reader(book):
    start=book.index(r'\subsection{预概形 \texorpdfstring{$\Proj(\SSS)$}{Proj(S)} 的闭子预概形}\hypertarget{heading:2:3.6}{}')
    stop=book.index(r'\subsection{',book.index(r'\egastatement{3.7.9}',start))
    body=book[start:stop].strip()
    body=re.sub(r'\\ega(?:par\{([\d.]+)\}|statement\{([\d.]+)\}\{[^{}]+\})',
                lambda m:m[0]+r'\hypertarget{r108:2:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{para:[013]:[\d.]+\}\{([\d.]+)\}',r'\1',body)
    return r"""\setcounter{chapter}{2}
\setcounter{section}{3}
\setcounter{subsection}{5}
\renewcommand{\B}{\mathscr B}
\markboth{第二章}{分次代数层的齐次谱}
"""+body.replace(r'\hyperlink{para:2:',r'\hyperlink{r108:2:')+'\n'
