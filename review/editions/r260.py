"""Chapter II, 6.6.1 through 6.6.5. Ampleness."""
import re

from delta import apply


def revise(book):
    return apply(book,'r260')


def reader(book):
    start=book.index(r'\subsection{应用：丰沛性的判别准则}',book.index('% BEGIN text/ch2.tex'))
    stop=book.index(r'\egastatement{6.6.6}{引理}',start+1)
    body=book[start:stop].strip().replace(r'\src{130--135}',r'\src{130--132}')
    body=re.sub(r'\\ega(?:par\{([\d.]+)\}|statement\{([\d.]+)\}\{[^{}]+\})',
                lambda m:m[0]+r'\hypertarget{r260:2:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{para:[013]:[\d.]+\}\{([\d.]+)\}',r'\1',body)
    return r"""\setcounter{chapter}{2}
\setcounter{section}{6}
\setcounter{subsection}{5}
\renewcommand{\B}{\mathscr B}
\markboth{第二章}{丰沛性的判别准则}
"""+body.replace(r'\hyperlink{para:2:',r'\hyperlink{r260:2:')+'\n'
