"""Chapter II, 8.14.1 through 8.14.7. Sheaves associated with graded modules."""
import re

from delta import apply


def revise(book):
    return apply(book,'r364')


def reader(book):
    start=book.index(r'\subsection{与分次 \texorpdfstring{$\SSS$}{S}-模相伴的层的补充}',book.index('% BEGIN text/ch2.tex'))
    stop=book.index(r'\egastatement{8.14.8}{命题}',start+1)
    body=book[start:stop].strip().replace(r'\src{197--203}',r'\src{197--200}',1)
    body=re.sub(r'\\ega(?:par\{([\d.]+)\}|statement\{([\d.]+)\}\{[^{}]+\})',
                lambda m:m[0]+r'\hypertarget{r364:2:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{para:[013]:[\d.]+\}\{([\d.]+)\}',r'\1',body)
    return r"""\setcounter{chapter}{2}
\setcounter{section}{8}
\setcounter{subsection}{13}
\renewcommand{\B}{\mathscr B}
\markboth{第二章}{与分次模相伴的层的补充}
"""+body.replace(r'\hyperlink{para:2:',r'\hyperlink{r364:2:')+'\n'
