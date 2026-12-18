"""Chapter II, 7.1.5 to 7.1.9. Discrete valuations."""
import re

from delta import apply


def revise(book):
    return apply(book,'r280')


def reader(book):
    start=book.index(r'\egapar{7.1.5}',book.index('% BEGIN text/ch2.tex'))
    stop=book.index(r'\subsection{分离性的赋值判别准则}',start+1)
    body=r'\src{139--141}'+'\n'+book[start:stop].strip()
    body=re.sub(r'\\ega(?:par\{([\d.]+)\}|statement\{([\d.]+)\}\{[^{}]+\})',
                lambda m:m[0]+r'\hypertarget{r280:2:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{para:[013]:[\d.]+\}\{([\d.]+)\}',r'\1',body)
    return r"""\setcounter{chapter}{2}
\setcounter{section}{7}
\setcounter{subsection}{1}
\renewcommand{\B}{\mathscr B}
\markboth{第二章}{赋值环的回顾}
"""+body.replace(r'\hyperlink{para:2:',r'\hyperlink{r280:2:')+'\n'
