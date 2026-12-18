"""Chapter II, 123--125."""
import re

from delta import apply


def revise(book):
    return apply(book,'r248')


def reader(book):
    start=book.index(r'\egapar{6.4.8}',book.index('% BEGIN text/ch2.tex'))
    stop=book.index(r'\subsection{可逆层的范数}',start+1)
    body=r'\src{123--125}'+'\n'+book[start:stop].strip()
    body=re.sub(r'\\ega(?:par\{([\d.]+)\}|statement\{([\d.]+)\}\{[^{}]+\})',
                lambda m:m[0]+r'\hypertarget{r248:2:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{para:[013]:[\d.]+\}\{([\d.]+)\}',r'\1',body)
    return r"""\setcounter{chapter}{2}
\setcounter{section}{6}
\setcounter{subsection}{4}
\renewcommand{\B}{\mathscr B}
\markboth{第二章}{模层自同态的行列式}
"""+body.replace(r'\hyperlink{para:2:',r'\hyperlink{r248:2:')+'\n'
