"""Chapter II, 8.10.1 through 8.10.7. Proof of the Grauert criterion."""
import re

from delta import apply


def revise(book):
    return apply(book,'r348')


def reader(book):
    start=book.index(r'\subsection{Grauert 丰沛性判别准则：证明}',book.index('% BEGIN text/ch2.tex'))
    stop=book.index(r'\subsection{收缩的唯一性}',start+1)
    body=book[start:stop].strip()
    body=re.sub(r'\\ega(?:par\{([\d.]+)\}|statement\{([\d.]+)\}\{[^{}]+\})',
                lambda m:m[0]+r'\hypertarget{r348:2:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{para:[013]:[\d.]+\}\{([\d.]+)\}',r'\1',body)
    return r"""\setcounter{chapter}{2}
\setcounter{section}{8}
\setcounter{subsection}{9}
\renewcommand{\B}{\mathscr B}
\markboth{第二章}{Grauert 丰沛性判别准则的证明}
"""+body.replace(r'\hyperlink{para:2:',r'\hyperlink{r348:2:')+'\n'
