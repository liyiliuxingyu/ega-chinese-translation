"""Chapter II, 7.1.1 to 7.1.4. Valuations and specializations."""
import re

from delta import apply


def revise(book):
    return apply(book,'r276')


def reader(book):
    start=book.index(r'\section{赋值判别准则}',book.index('% BEGIN text/ch2.tex'))
    stop=book.index(r'\egapar{7.1.5}',start+1)
    body=book[start:stop].strip().replace(r'\src{138--141}',r'\src{138--139}')
    body=re.sub(r'\\ega(?:par\{([\d.]+)\}|statement\{([\d.]+)\}\{[^{}]+\})',
                lambda m:m[0]+r'\hypertarget{r276:2:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{para:[013]:[\d.]+\}\{([\d.]+)\}',r'\1',body)
    return r"""\setcounter{chapter}{2}
\setcounter{section}{6}
\setcounter{subsection}{7}
\renewcommand{\B}{\mathscr B}
\markboth{第二章}{赋值判别准则}
"""+body.replace(r'\hyperlink{para:2:',r'\hyperlink{r276:2:')+'\n'
