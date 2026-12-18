"""Chapter II, 6.6.6 through 6.6.10. A finite birational model."""
import re

from delta import apply


def revise(book):
    return apply(book,'r264')


def reader(book):
    start=book.index(r'\egastatement{6.6.6}{引理}',book.index('% BEGIN text/ch2.tex'))
    stop=book.index(r'\egastatement{6.6.11}{命题}',start+1)
    body=r'\src{132--134}'+'\n'+book[start:stop].strip()
    body=re.sub(r'\\ega(?:par\{([\d.]+)\}|statement\{([\d.]+)\}\{[^{}]+\})',
                lambda m:m[0]+r'\hypertarget{r264:2:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{para:[013]:[\d.]+\}\{([\d.]+)\}',r'\1',body)
    return r"""\setcounter{chapter}{2}
\setcounter{section}{6}
\setcounter{subsection}{6}
\renewcommand{\B}{\mathscr B}
\markboth{第二章}{丰沛性的判别准则}
"""+body.replace(r'\hyperlink{para:2:',r'\hyperlink{r264:2:')+'\n'
