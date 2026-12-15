"""Chapter II, 6.1.1 through 6.1.4. Integral and finite morphisms."""
import re

from delta import apply


def revise(book):
    return apply(book,'r212')


def reader(book):
    start=book.index(r'\section{整态射与有限态射}',book.index('% BEGIN text/ch2.tex'))
    stop=book.index(r'\egastatement{6.1.5}{命题}',start+1)
    body=book[start:stop].strip().replace(r'\src{110--114}',r'\src{110--111}')
    body=re.sub(r'\\ega(?:par\{([\d.]+)\}|statement\{([\d.]+)\}\{[^{}]+\})',
                lambda m:m[0]+r'\hypertarget{r212:2:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{para:[013]:[\d.]+\}\{([\d.]+)\}',r'\1',body)
    return r"""\setcounter{chapter}{2}
\setcounter{section}{5}
\setcounter{subsection}{0}
\renewcommand{\B}{\mathscr B}
\markboth{第二章}{整态射与有限态射}
"""+body.replace(r'\hyperlink{para:2:',r'\hyperlink{r212:2:')+'\n'
