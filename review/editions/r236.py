"""Chapter II, 6.3.6 through 6.3.10. Normalization."""
import re

from delta import apply


def revise(book):
    return apply(book,'r236')


def reader(book):
    start=book.index(r'\egapar{6.3.6}',book.index('% BEGIN text/ch2.tex'))
    stop=book.index(r'\subsection{模层自同态的行列式}',start+1)
    body=r'\src{118--120}'+'\n'+book[start:stop].strip()
    body=re.sub(r'\\ega(?:par\{([\d.]+)\}|statement\{([\d.]+)\}\{[^{}]+\})',
                lambda m:m[0]+r'\hypertarget{r236:2:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{para:[013]:[\d.]+\}\{([\d.]+)\}',r'\1',body)
    return r"""\setcounter{chapter}{2}
\setcounter{section}{6}
\setcounter{subsection}{3}
\renewcommand{\B}{\mathscr B}
\markboth{第二章}{预概形的整闭包}
"""+body.replace(r'\hyperlink{para:2:',r'\hyperlink{r236:2:')+'\n'
