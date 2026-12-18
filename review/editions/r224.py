"""Chapter II, 6.2.1 through 6.2.4. Quasi-finite morphisms."""
import re

from delta import apply


def revise(book):
    return apply(book,'r224')


def reader(book):
    start=book.index(r'\subsection{拟有限态射}',book.index('% BEGIN text/ch2.tex'))
    stop=book.index(r'\egastatement{6.2.5}{命题}',start+1)
    body=book[start:stop].strip().replace(r'\src{114--116}',r'\src{114--116}')
    body=re.sub(r'\\ega(?:par\{([\d.]+)\}|statement\{([\d.]+)\}\{[^{}]+\})',
                lambda m:m[0]+r'\hypertarget{r224:2:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{para:[013]:[\d.]+\}\{([\d.]+)\}',r'\1',body)
    return r"""\setcounter{chapter}{2}
\setcounter{section}{6}
\setcounter{subsection}{1}
\renewcommand{\B}{\mathscr B}
\markboth{第二章}{拟有限态射}
"""+body.replace(r'\hyperlink{para:2:',r'\hyperlink{r224:2:')+'\n'
