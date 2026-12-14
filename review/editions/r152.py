"""Chapter II, 4.6.1 through 4.6.7. Relatively ample sheaves."""
import re

from delta import apply


def revise(book):
    return apply(book,'r152')


def reader(book):
    start=book.index(r'\subsection{相对丰沛层}')
    stop=book.index(r'\egastatement{4.6.8}{命题}',start+1)
    body=book[start:stop].strip().replace(r'\src{89--94}',r'\src{89--90}')
    body=re.sub(r'\\ega(?:par\{([\d.]+)\}|statement\{([\d.]+)\}\{[^{}]+\})',
                lambda m:m[0]+r'\hypertarget{r152:2:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{para:[013]:[\d.]+\}\{([\d.]+)\}',r'\1',body)
    return r"""\setcounter{chapter}{2}
\setcounter{section}{4}
\setcounter{subsection}{5}
\renewcommand{\B}{\mathscr B}
\markboth{第二章}{射影丛。丰沛层}
"""+body.replace(r'\hyperlink{para:2:',r'\hyperlink{r152:2:')+'\n'
