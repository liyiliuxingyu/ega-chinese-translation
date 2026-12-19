"""Chapter II, 7.4.7 to 7.4.12. Complete curves."""
import re

from delta import apply


def revise(book):
    return apply(book,'r308')


def reader(book):
    start=book.index(r'\egapar{7.4.7}',book.index('% BEGIN text/ch2.tex'))
    stop=book.index(r'\egastatement{7.4.13}{推论}',start+1)
    body=r'\src{149--151}'+'\n'+book[start:stop].strip()
    body=re.sub(r'\\ega(?:par\{([\d.]+)\}|statement\{([\d.]+)\}\{[^{}]+\})',
                lambda m:m[0]+r'\hypertarget{r308:2:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{para:[013]:[\d.]+\}\{([\d.]+)\}',r'\1',body)
    return r"""\setcounter{chapter}{2}
\setcounter{section}{7}
\setcounter{subsection}{4}
\renewcommand{\B}{\mathscr B}
\markboth{第二章}{代数曲线与一维函数域}
"""+body.replace(r'\hyperlink{para:2:',r'\hyperlink{r308:2:')+'\n'
