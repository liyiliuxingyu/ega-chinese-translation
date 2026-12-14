"""Chapter II, 4.4.1 through 4.4.7. Very ample sheaves."""
import re

from delta import apply


def revise(book):
    return apply(book,'r132')


def reader(book):
    start=book.index(r'\subsection{到射影丛的浸入。甚丰沛层}')
    stop=book.index(r'\egastatement{4.4.8}{命题}',start+1)
    body=book[start:stop].strip().replace(r'\src{78--83}',r'\src{78--80}')
    body=re.sub(r'\\ega(?:par\{([\d.]+)\}|statement\{([\d.]+)\}\{[^{}]+\})',
                lambda m:m[0]+r'\hypertarget{r132:2:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{para:[013]:[\d.]+\}\{([\d.]+)\}',r'\1',body)
    return r"""\setcounter{chapter}{2}
\setcounter{section}{4}
\setcounter{subsection}{3}
\renewcommand{\B}{\mathscr B}
\markboth{第二章}{射影丛。丰沛层}
"""+body.replace(r'\hyperlink{para:2:',r'\hyperlink{r132:2:')+'\n'
