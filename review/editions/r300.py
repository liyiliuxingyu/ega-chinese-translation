"""Chapter II, 7.3.10 to 7.3.12. Valuations of the function field."""
import re

from delta import apply


def revise(book):
    return apply(book,'r300')


def reader(book):
    start=book.index(r'\egastatement{7.3.10}{推论}',book.index('% BEGIN text/ch2.tex'))
    stop=book.index(r'\subsection{代数曲线与一维函数域}',start+1)
    body=r'\src{146--147}'+'\n'+book[start:stop].strip()
    body=re.sub(r'\\ega(?:par\{([\d.]+)\}|statement\{([\d.]+)\}\{[^{}]+\})',
                lambda m:m[0]+r'\hypertarget{r300:2:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{para:[013]:[\d.]+\}\{([\d.]+)\}',r'\1',body)
    return r"""\setcounter{chapter}{2}
\setcounter{section}{7}
\setcounter{subsection}{3}
\renewcommand{\B}{\mathscr B}
\markboth{第二章}{固有性的赋值判别准则}
"""+body.replace(r'\hyperlink{para:2:',r'\hyperlink{r300:2:')+'\n'
