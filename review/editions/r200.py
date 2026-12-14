"""Chapter II, 5.5.5 through 5.5.8. Projective morphisms and affine opens."""
import re

from delta import apply


def revise(book):
    return apply(book,'r200')


def reader(book):
    start=book.index(r'\egastatement{5.5.5}{命题}',book.index('% BEGIN text/ch2.tex'))
    stop=book.index(r'\subsection{Chow 引理}',start+1)
    body=r'\src{105--106}'+'\n'+book[start:stop].strip()
    body=re.sub(r'\\ega(?:par\{([\d.]+)\}|statement\{([\d.]+)\}\{[^{}]+\})',
                lambda m:m[0]+r'\hypertarget{r200:2:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{para:[013]:[\d.]+\}\{([\d.]+)\}',r'\1',body)
    return r"""\setcounter{chapter}{2}
\setcounter{section}{5}
\setcounter{subsection}{5}
\renewcommand{\B}{\mathscr B}
\markboth{第二章}{射影态射}
"""+body.replace(r'\hyperlink{para:2:',r'\hyperlink{r200:2:')+'\n'
