"""Chapter II, 8.8.1 through 8.8.6.1. Ample sheaves and contractions."""
import re

from delta import apply


def revise(book):
    return apply(book,'r340')


def reader(book):
    start=book.index(r'\subsection{丰沛层与收缩}',book.index('% BEGIN text/ch2.tex'))
    stop=book.index(r'\subsection{Grauert 丰沛性判别准则：陈述}',start+1)
    body=book[start:stop].strip()
    body=re.sub(r'\\ega(?:par\{([\d.]+)\}|statement\{([\d.]+)\}\{[^{}]+\})',
                lambda m:m[0]+r'\hypertarget{r340:2:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{para:[013]:[\d.]+\}\{([\d.]+)\}',r'\1',body)
    return r"""\setcounter{chapter}{2}
\setcounter{section}{8}
\setcounter{subsection}{7}
\renewcommand{\B}{\mathscr B}
\markboth{第二章}{丰沛层与收缩}
"""+body.replace(r'\hyperlink{para:2:',r'\hyperlink{r340:2:')+'\n'
