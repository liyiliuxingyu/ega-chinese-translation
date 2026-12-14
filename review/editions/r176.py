"""Chapter II, 5.2.1 and 5.2.1.1. Serre criterion."""
import re

from delta import apply


def revise(book):
    return apply(book,'r176')


def reader(book):
    start=book.index(r'\subsection{Serre 判别准则}')
    stop=book.index(r'\egastatement{5.2.2}{推论}',start+1)
    body=book[start:stop].split(r'\NewNote{')[0].strip().replace(r'\src{97--99}',r'\src{97--98}')
    body=re.sub(r'\\ega(?:par\{([\d.]+)\}|statement\{([\d.]+)\}\{[^{}]+\})',
                lambda m:m[0]+r'\hypertarget{r176:2:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{para:[013]:[\d.]+\}\{([\d.]+)\}',r'\1',body)
    return r"""\setcounter{chapter}{2}
\setcounter{section}{5}
\setcounter{subsection}{1}
\renewcommand{\B}{\mathscr B}
\markboth{第二章}{Serre 判别准则}
"""+body.replace(r'\hyperlink{para:2:',r'\hyperlink{r176:2:')+'\n'
