"""Chapter II, 8.3.6 through 8.4.4. Punctured cones and projective closures."""
import re

from delta import apply


def revise(book):
    return apply(book,'r328')


def reader(book):
    start=book.index(r'\egastatement{8.3.6}{推论}',book.index('% BEGIN text/ch2.tex'))
    stop=book.index(r'\subsection{函子性质}',start+1)
    body=r'\src{165--168}'+'\n'+book[start:stop].strip()
    body=re.sub(r'\\ega(?:par\{([\d.]+)\}|statement\{([\d.]+)\}\{[^{}]+\})',
                lambda m:m[0]+r'\hypertarget{r328:2:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{para:[013]:[\d.]+\}\{([\d.]+)\}',r'\1',body)
    return r"""\setcounter{chapter}{2}
\setcounter{section}{8}
\setcounter{subsection}{3}
\renewcommand{\B}{\mathscr B}
\markboth{第二章}{投影锥与向量丛的射影闭包}
"""+body.replace(r'\hyperlink{para:2:',r'\hyperlink{r328:2:')+'\n'
