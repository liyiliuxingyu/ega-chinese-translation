"""Chapter II, 8.3.1 through 8.3.5.3. Projecting cones."""
import re

from delta import apply


def revise(book):
    return apply(book,'r324')


def reader(book):
    start=book.index(r'\subsection{投影锥}',book.index('% BEGIN text/ch2.tex'))
    stop=book.index(r'\egastatement{8.3.6}{推论}',start+1)
    body=book[start:stop].strip().replace(r'\src{162--168}',r'\src{162--165}')
    body=re.sub(r'\\ega(?:par\{([\d.]+)\}|statement\{([\d.]+)\}\{[^{}]+\})',
                lambda m:m[0]+r'\hypertarget{r324:2:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{para:[013]:[\d.]+\}\{([\d.]+)\}',r'\1',body)
    return r"""\setcounter{chapter}{2}
\setcounter{section}{8}
\setcounter{subsection}{2}
\renewcommand{\B}{\mathscr B}
\markboth{第二章}{投影锥}
"""+body.replace(r'\hyperlink{para:2:',r'\hyperlink{r324:2:')+'\n'
