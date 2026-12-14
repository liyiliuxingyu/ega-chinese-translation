"""Chapter II, 5.4.6 through 5.4.10. Universally closed morphisms."""
import re

from delta import apply


def revise(book):
    return apply(book,'r192')


def reader(book):
    start=book.index(r'\egastatement{5.4.6}{推论}',book.index('% BEGIN text/ch2.tex'))
    stop=book.index(r'\subsection{射影态射}',start+1)
    body=r'\src{102--103}'+'\n'+book[start:stop].strip()
    body=re.sub(r'\\ega(?:par\{([\d.]+)\}|statement\{([\d.]+)\}\{[^{}]+\})',
                lambda m:m[0]+r'\hypertarget{r192:2:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{para:[013]:[\d.]+\}\{([\d.]+)\}',r'\1',body)
    return r"""\setcounter{chapter}{2}
\setcounter{section}{5}
\setcounter{subsection}{4}
\renewcommand{\B}{\mathscr B}
\markboth{第二章}{固有态射与普遍闭态射}
"""+body.replace(r'\hyperlink{para:2:',r'\hyperlink{r192:2:')+'\n'
