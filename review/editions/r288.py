"""Chapter II, 7.3.1 to 7.3.4. Sections over a valuation ring."""
import re

from delta import apply


def revise(book):
    return apply(book,'r288')


def reader(book):
    start=book.index(r'\subsection{固有性的赋值判别准则}',book.index('% BEGIN text/ch2.tex'))
    stop=book.index(r'\egastatement{7.3.5}{推论}',start+1)
    body=book[start:stop].strip().replace(r'\src{143--147}',r'\src{143--144}')
    body=re.sub(r'\\ega(?:par\{([\d.]+)\}|statement\{([\d.]+)\}\{[^{}]+\})',
                lambda m:m[0]+r'\hypertarget{r288:2:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{para:[013]:[\d.]+\}\{([\d.]+)\}',r'\1',body)
    return r"""\setcounter{chapter}{2}
\setcounter{section}{7}
\setcounter{subsection}{2}
\renewcommand{\B}{\mathscr B}
\markboth{第二章}{固有性的赋值判别准则}
"""+body.replace(r'\hyperlink{para:2:',r'\hyperlink{r288:2:')+'\n'
