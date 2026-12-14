"""Chapter II, 5.6.2 and 5.6.3. Corollaries of Chow lemma."""
import re

from delta import apply


def revise(book):
    return apply(book,'r208')


def reader(book):
    start=book.index(r'\egastatement{5.6.2}{推论}',book.index('% BEGIN text/ch2.tex'))
    stop=book.index(r'\section{整态射与有限态射}',start+1)
    body=r'\src{109--110}'+'\n'+book[start:stop].strip()
    body=re.sub(r'\\ega(?:par\{([\d.]+)\}|statement\{([\d.]+)\}\{[^{}]+\})',
                lambda m:m[0]+r'\hypertarget{r208:2:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{para:[013]:[\d.]+\}\{([\d.]+)\}',r'\1',body)
    return r"""\setcounter{chapter}{2}
\setcounter{section}{5}
\setcounter{subsection}{6}
\renewcommand{\B}{\mathscr B}
\markboth{第二章}{Chow 引理}
"""+body.replace(r'\hyperlink{para:2:',r'\hyperlink{r208:2:')+'\n'
