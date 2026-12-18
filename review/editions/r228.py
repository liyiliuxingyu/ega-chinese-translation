"""Chapter II, 6.2.5 through 6.2.7. Complete noetherian local bases."""
import re

from delta import apply


def revise(book):
    return apply(book,'r228')


def reader(book):
    start=book.index(r'\egastatement{6.2.5}{命题}',book.index('% BEGIN text/ch2.tex'))
    stop=book.index(r'\subsection{预概形的整闭包}',start+1)
    body=r'\src{116}'+'\n'+book[start:stop].strip()
    body=re.sub(r'\\ega(?:par\{([\d.]+)\}|statement\{([\d.]+)\}\{[^{}]+\})',
                lambda m:m[0]+r'\hypertarget{r228:2:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{para:[013]:[\d.]+\}\{([\d.]+)\}',r'\1',body)
    return r"""\setcounter{chapter}{2}
\setcounter{section}{6}
\setcounter{subsection}{2}
\renewcommand{\B}{\mathscr B}
\markboth{第二章}{拟有限态射}
"""+body.replace(r'\hyperlink{para:2:',r'\hyperlink{r228:2:')+'\n'
