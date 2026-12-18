"""Chapter II, 6.6.11 to 6.6.13. Equalizing ranks."""
import re

from delta import apply


def revise(book):
    return apply(book,'r268')


def reader(book):
    start=book.index(r'\egastatement{6.6.11}{命题}',book.index('% BEGIN text/ch2.tex'))
    stop=book.index(r'\subsection{Chevalley 定理}',start+1)
    body=r'\src{134--135}'+'\n'+book[start:stop].strip()
    body=re.sub(r'\\ega(?:par\{([\d.]+)\}|statement\{([\d.]+)\}\{[^{}]+\})',
                lambda m:m[0]+r'\hypertarget{r268:2:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{para:[013]:[\d.]+\}\{([\d.]+)\}',r'\1',body)
    return r"""\setcounter{chapter}{2}
\setcounter{section}{6}
\setcounter{subsection}{6}
\renewcommand{\B}{\mathscr B}
\markboth{第二章}{丰沛性的判别准则}
"""+body.replace(r'\hyperlink{para:2:',r'\hyperlink{r268:2:')+'\n'
