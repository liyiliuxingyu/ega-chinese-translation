"""Chapter II, 8.11.1 through 8.11.8. Uniqueness of contractions."""
import re

from delta import apply


def revise(book):
    return apply(book,'r352')


def reader(book):
    start=book.index(r'\subsection{收缩的唯一性}',book.index('% BEGIN text/ch2.tex'))
    stop=book.index(r'\subsection{投影锥上的拟凝聚层}',start+1)
    body=book[start:stop].strip()
    body=re.sub(r'\\ega(?:par\{([\d.]+)\}|statement\{([\d.]+)\}\{[^{}]+\})',
                lambda m:m[0]+r'\hypertarget{r352:2:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{para:[013]:[\d.]+\}\{([\d.]+)\}',r'\1',body)
    return r"""\setcounter{chapter}{2}
\setcounter{section}{8}
\setcounter{subsection}{10}
\renewcommand{\B}{\mathscr B}
\markboth{第二章}{收缩的唯一性}
"""+body.replace(r'\hyperlink{para:2:',r'\hyperlink{r352:2:')+'\n'
