"""Chapter II, 5.6.1. Chow lemma."""
import re

from delta import apply


def revise(book):
    return apply(book,'r204')


def reader(book):
    start=book.index(r'\subsection{Chow 引理}',book.index('% BEGIN text/ch2.tex'))
    stop=book.index(r'\egastatement{5.6.2}{推论}',start+1)
    body=book[start:stop].strip().replace(r'\src{106--110}',r'\src{106--109}')
    body=re.sub(r'\\ega(?:par\{([\d.]+)\}|statement\{([\d.]+)\}\{[^{}]+\})',
                lambda m:m[0]+r'\hypertarget{r204:2:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{para:[013]:[\d.]+\}\{([\d.]+)\}',r'\1',body)
    return r"""\setcounter{chapter}{2}
\setcounter{section}{5}
\setcounter{subsection}{5}
\renewcommand{\B}{\mathscr B}
\markboth{第二章}{Chow 引理}
"""+body.replace(r'\hyperlink{para:2:',r'\hyperlink{r204:2:')+'\n'
