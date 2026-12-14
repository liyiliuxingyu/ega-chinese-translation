"""Chapter II, 5.5.1 through 5.5.4. Projective morphisms."""
import re

from delta import apply


def revise(book):
    return apply(book,'r196')


def reader(book):
    start=book.index(r'\subsection{射影态射}',book.index('% BEGIN text/ch2.tex'))
    stop=book.index(r'\egastatement{5.5.5}{命题}',start+1)
    body=book[start:stop].strip().replace(r'\src{103--106}',r'\src{103--105}')
    body=re.sub(r'\\ega(?:par\{([\d.]+)\}|statement\{([\d.]+)\}\{[^{}]+\})',
                lambda m:m[0]+r'\hypertarget{r196:2:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{para:[013]:[\d.]+\}\{([\d.]+)\}',r'\1',body)
    return r"""\setcounter{chapter}{2}
\setcounter{section}{5}
\setcounter{subsection}{4}
\renewcommand{\B}{\mathscr B}
\markboth{第二章}{射影态射}
"""+body.replace(r'\hyperlink{para:2:',r'\hyperlink{r196:2:')+'\n'
