"""Chapter II, 5.2.2 through 5.2.4. Serre criterion."""
import re

from delta import apply


def revise(book):
    return apply(book,'r180')


def reader(book):
    start=book.index(r'\egastatement{5.2.2}{推论}')
    stop=book.index(r'\subsection{拟射影态射}',start+1)
    body=r'\src{98--99}'+'\n'+book[start:stop].strip()
    body=re.sub(r'\\ega(?:par\{([\d.]+)\}|statement\{([\d.]+)\}\{[^{}]+\})',
                lambda m:m[0]+r'\hypertarget{r180:2:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{para:[013]:[\d.]+\}\{([\d.]+)\}',r'\1',body)
    return r"""\setcounter{chapter}{2}
\setcounter{section}{5}
\setcounter{subsection}{2}
\renewcommand{\B}{\mathscr B}
\markboth{第二章}{Serre 判别准则}
"""+body.replace(r'\hyperlink{para:2:',r'\hyperlink{r180:2:')+'\n'
