"""Chapter II, 4.6.14 through 4.6.18. Relatively ample sheaves."""
import re

from delta import apply


def revise(book):
    return apply(book,'r164')


def reader(book):
    start=book.index(r'\egastatement{4.6.14}{注记}')
    stop=book.index(r'\section{拟仿射态射；拟射影态射；固有态射；射影态射}',start+1)
    body=r'\src{93--94}'+'\n'+book[start:stop].strip()
    body=re.sub(r'\\ega(?:par\{([\d.]+)\}|statement\{([\d.]+)\}\{[^{}]+\})',
                lambda m:m[0]+r'\hypertarget{r164:2:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{para:[013]:[\d.]+\}\{([\d.]+)\}',r'\1',body)
    return r"""\setcounter{chapter}{2}
\setcounter{section}{4}
\setcounter{subsection}{6}
\renewcommand{\B}{\mathscr B}
\markboth{第二章}{射影丛。丰沛层}
"""+body.replace(r'\hyperlink{para:2:',r'\hyperlink{r164:2:')+'\n'
