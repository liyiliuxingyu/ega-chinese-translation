"""Chapter II, 6.4.1 through 6.4.3. Determinants."""
import re

from delta import apply


def revise(book):
    return apply(book,'r240')


def reader(book):
    start=book.index(r'\subsection{模层自同态的行列式}',book.index('% BEGIN text/ch2.tex'))
    stop=book.index(r'\egastatement{6.4.4}{推论}',start+1)
    body=book[start:stop].strip().replace(r'\src{120--125}',r'\src{120--121}')
    body=re.sub(r'\\ega(?:par\{([\d.]+)\}|statement\{([\d.]+)\}\{[^{}]+\})',
                lambda m:m[0]+r'\hypertarget{r240:2:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{para:[013]:[\d.]+\}\{([\d.]+)\}',r'\1',body)
    return r"""\setcounter{chapter}{2}
\setcounter{section}{6}
\setcounter{subsection}{3}
\renewcommand{\B}{\mathscr B}
\markboth{第二章}{模层自同态的行列式}
"""+body.replace(r'\hyperlink{para:2:',r'\hyperlink{r240:2:')+'\n'
