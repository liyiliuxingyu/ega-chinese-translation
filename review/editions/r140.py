"""Chapter II, 4.5.1 through 4.5.5. Ample sheaves."""
import re

from delta import apply


def revise(book):
    return apply(book,'r140')


def reader(book):
    start=book.index(r'\subsection{丰沛层}')
    stop=book.index(r'\egastatement{4.5.6}{命题}',start+1)
    body=book[start:stop].strip().replace(r'\src{83--89}',r'\src{83--85}')
    body=re.sub(r'\\ega(?:par\{([\d.]+)\}|statement\{([\d.]+)\}\{[^{}]+\})',
                lambda m:m[0]+r'\hypertarget{r140:2:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{para:[013]:[\d.]+\}\{([\d.]+)\}',r'\1',body)
    return r"""\setcounter{chapter}{2}
\setcounter{section}{4}
\setcounter{subsection}{4}
\renewcommand{\B}{\mathscr B}
\markboth{第二章}{射影丛。丰沛层}
"""+body.replace(r'\hyperlink{para:2:',r'\hyperlink{r140:2:')+'\n'
