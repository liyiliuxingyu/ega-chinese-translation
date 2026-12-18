"""Chapter II, 6.4.4 through 6.4.7. Integral and reduced bases."""
import re

from delta import apply


def revise(book):
    return apply(book,'r244')


def reader(book):
    start=book.index(r'\egastatement{6.4.4}{推论}',book.index('% BEGIN text/ch2.tex'))
    stop=book.index(r'\egapar{6.4.8}',start+1)
    body=r'\src{122--123}'+'\n'+book[start:stop].strip()
    body=re.sub(r'\\ega(?:par\{([\d.]+)\}|statement\{([\d.]+)\}\{[^{}]+\})',
                lambda m:m[0]+r'\hypertarget{r244:2:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{para:[013]:[\d.]+\}\{([\d.]+)\}',r'\1',body)
    return r"""\setcounter{chapter}{2}
\setcounter{section}{6}
\setcounter{subsection}{4}
\renewcommand{\B}{\mathscr B}
\markboth{第二章}{模层自同态的行列式}
"""+body.replace(r'\hyperlink{para:2:',r'\hyperlink{r244:2:')+'\n'
