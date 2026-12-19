"""Chapter II, 8.2.1 through 8.2.15. Graded localization."""
import re

from delta import apply


def revise(book):
    return apply(book,'r320')


def reader(book):
    start=book.index(r'\subsection{分次环局部化的初步结果}',book.index('% BEGIN text/ch2.tex'))
    stop=book.index(r'\subsection{投影锥}',start+1)
    body=book[start:stop].strip()
    body=re.sub(r'\\ega(?:par\{([\d.]+)\}|statement\{([\d.]+)\}\{[^{}]+\})',
                lambda m:m[0]+r'\hypertarget{r320:2:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{para:[013]:[\d.]+\}\{([\d.]+)\}',r'\1',body)
    return r"""\setcounter{chapter}{2}
\setcounter{section}{8}
\setcounter{subsection}{1}
\renewcommand{\B}{\mathscr B}
\markboth{第二章}{分次环局部化的初步结果}
"""+body.replace(r'\hyperlink{para:2:',r'\hyperlink{r320:2:')+'\n'
