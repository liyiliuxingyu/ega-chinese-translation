"""Chapter II, 7.4.1 to 7.4.6. Algebraic curves."""
import re

from delta import apply


def revise(book):
    return apply(book,'r304')


def reader(book):
    start=book.index(r'\subsection{代数曲线与一维函数域}',book.index('% BEGIN text/ch2.tex'))
    stop=book.index(r'\egapar{7.4.7}',start+1)
    body=book[start:stop].strip().replace(r'\src{148--152}',r'\src{148--149}')
    body=re.sub(r'\\ega(?:par\{([\d.]+)\}|statement\{([\d.]+)\}\{[^{}]+\})',
                lambda m:m[0]+r'\hypertarget{r304:2:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{para:[013]:[\d.]+\}\{([\d.]+)\}',r'\1',body)
    return r"""\setcounter{chapter}{2}
\setcounter{section}{7}
\setcounter{subsection}{3}
\renewcommand{\B}{\mathscr B}
\markboth{第二章}{代数曲线与一维函数域}
"""+body.replace(r'\hyperlink{para:2:',r'\hyperlink{r304:2:')+'\n'
