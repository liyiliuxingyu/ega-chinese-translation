"""Chapter II, 6.1.5 through 6.1.11. Stability and closedness."""
import re

from delta import apply


def revise(book):
    return apply(book,'r216')


def reader(book):
    start=book.index(r'\egastatement{6.1.5}{命题}',book.index('% BEGIN text/ch2.tex'))
    stop=book.index(r'\egastatement{6.1.12}{命题}',start+1)
    body=r'\src{111--113}'+'\n'+book[start:stop].strip()
    body=re.sub(r'\\ega(?:par\{([\d.]+)\}|statement\{([\d.]+)\}\{[^{}]+\})',
                lambda m:m[0]+r'\hypertarget{r216:2:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{para:[013]:[\d.]+\}\{([\d.]+)\}',r'\1',body)
    return r"""\setcounter{chapter}{2}
\setcounter{section}{6}
\setcounter{subsection}{1}
\renewcommand{\B}{\mathscr B}
\markboth{第二章}{在另一预概形上为整的预概形}
"""+body.replace(r'\hyperlink{para:2:',r'\hyperlink{r216:2:')+'\n'
