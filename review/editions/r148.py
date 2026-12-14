"""Chapter II, 4.5.13 through 4.5.14. Ample sheaves."""
import re

from delta import apply


def revise(book):
    return apply(book,'r148')


def reader(book):
    start=book.index(r'\egastatement{4.5.13}{命题}')
    stop=book.index(r'\subsection{相对丰沛层}',start+1)
    body=r'\src{87--89}'+'\n'+book[start:stop].strip()
    body=re.sub(r'\\ega(?:par\{([\d.]+)\}|statement\{([\d.]+)\}\{[^{}]+\})',
                lambda m:m[0]+r'\hypertarget{r148:2:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{para:[013]:[\d.]+\}\{([\d.]+)\}',r'\1',body)
    return r"""\setcounter{chapter}{2}
\setcounter{section}{4}
\setcounter{subsection}{5}
\renewcommand{\B}{\mathscr B}
\markboth{第二章}{射影丛。丰沛层}
"""+body.replace(r'\hyperlink{para:2:',r'\hyperlink{r148:2:')+'\n'
