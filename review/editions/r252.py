"""Chapter II, 6.5.1 through 6.5.4. Norms and base change."""
import re

from delta import apply


def revise(book):
    return apply(book,'r252')


def reader(book):
    start=book.index(r'\subsection{可逆层的范数}',book.index('% BEGIN text/ch2.tex'))
    stop=book.index(r'\egapar{6.5.5}',start+1)
    body=book[start:stop].strip().replace(r'\src{125--130}',r'\src{125--129}')
    body=re.sub(r'\\ega(?:par\{([\d.]+)\}|statement\{([\d.]+)\}\{[^{}]+\})',
                lambda m:m[0]+r'\hypertarget{r252:2:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{para:[013]:[\d.]+\}\{([\d.]+)\}',r'\1',body)
    return r"""\setcounter{chapter}{2}
\setcounter{section}{6}
\setcounter{subsection}{4}
\renewcommand{\B}{\mathscr B}
\markboth{第二章}{可逆层的范数}
"""+body.replace(r'\hyperlink{para:2:',r'\hyperlink{r252:2:')+'\n'
