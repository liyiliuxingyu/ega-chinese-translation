"""Chapter II, 4.2.7 through 4.2.10. Morphisms to projective bundles."""
import re

from delta import apply


def revise(book):
    return apply(book,'r124')


def reader(book):
    start=book.index(r'\egastatement{4.2.7}{注记}')
    stop=book.index(r'\subsection{Segre 态射}',start+1)
    body=r'\src{75--76}'+'\n'+book[start:stop].strip()
    body=re.sub(r'\\ega(?:par\{([\d.]+)\}|statement\{([\d.]+)\}\{[^{}]+\})',
                lambda m:m[0]+r'\hypertarget{r124:2:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{para:[013]:[\d.]+\}\{([\d.]+)\}',r'\1',body)
    return r"""\setcounter{chapter}{2}
\setcounter{section}{4}
\setcounter{subsection}{1}
\renewcommand{\B}{\mathscr B}
\markboth{第二章}{射影丛。丰沛层}
"""+body.replace(r'\hyperlink{para:2:',r'\hyperlink{r124:2:')+'\n'
