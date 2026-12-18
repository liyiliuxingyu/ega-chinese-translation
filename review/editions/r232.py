"""Chapter II, 6.3.1 through 6.3.5. Integral closure."""
import re

from delta import apply


def revise(book):
    return apply(book,'r232')


def reader(book):
    start=book.index(r'\subsection{预概形的整闭包}',book.index('% BEGIN text/ch2.tex'))
    stop=book.index(r'\egapar{6.3.6}',start+1)
    body=book[start:stop].strip().replace(r'\src{116--120}',r'\src{116--118}')
    body=re.sub(r'\\ega(?:par\{([\d.]+)\}|statement\{([\d.]+)\}\{[^{}]+\})',
                lambda m:m[0]+r'\hypertarget{r232:2:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{para:[013]:[\d.]+\}\{([\d.]+)\}',r'\1',body)
    return r"""\setcounter{chapter}{2}
\setcounter{section}{6}
\setcounter{subsection}{2}
\renewcommand{\B}{\mathscr B}
\markboth{第二章}{预概形的整闭包}
"""+body.replace(r'\hyperlink{para:2:',r'\hyperlink{r232:2:')+'\n'
