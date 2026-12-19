"""Chapter II, 7.3.8 to 7.3.9. Universal closedness and properness."""
import re

from delta import apply


def revise(book):
    return apply(book,'r296')


def reader(book):
    start=book.index(r'\egastatement{7.3.8}{定理}',book.index('% BEGIN text/ch2.tex'))
    stop=book.index(r'\egastatement{7.3.10}{推论}',start+1)
    body=r'\src{144--146}'+'\n'+book[start:stop].strip()
    body=re.sub(r'\\ega(?:par\{([\d.]+)\}|statement\{([\d.]+)\}\{[^{}]+\})',
                lambda m:m[0]+r'\hypertarget{r296:2:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{para:[013]:[\d.]+\}\{([\d.]+)\}',r'\1',body)
    return r"""\setcounter{chapter}{2}
\setcounter{section}{7}
\setcounter{subsection}{3}
\renewcommand{\B}{\mathscr B}
\markboth{第二章}{固有性的赋值判别准则}
"""+body.replace(r'\hyperlink{para:2:',r'\hyperlink{r296:2:')+'\n'
