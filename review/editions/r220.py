"""Chapter II, 6.1.12 through 6.1.15. Finite morphisms and rational sections."""
import re

from delta import apply


def revise(book):
    return apply(book,'r220')


def reader(book):
    start=book.index(r'\egastatement{6.1.12}{命题}',book.index('% BEGIN text/ch2.tex'))
    stop=book.index(r'\subsection{拟有限态射}',start+1)
    body=r'\src{113--114}'+'\n'+book[start:stop].strip()
    body=re.sub(r'\\ega(?:par\{([\d.]+)\}|statement\{([\d.]+)\}\{[^{}]+\})',
                lambda m:m[0]+r'\hypertarget{r220:2:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{para:[013]:[\d.]+\}\{([\d.]+)\}',r'\1',body)
    return r"""\setcounter{chapter}{2}
\setcounter{section}{6}
\setcounter{subsection}{1}
\renewcommand{\B}{\mathscr B}
\markboth{第二章}{在另一预概形上为整的预概形}
"""+body.replace(r'\hyperlink{para:2:',r'\hyperlink{r220:2:')+'\n'
