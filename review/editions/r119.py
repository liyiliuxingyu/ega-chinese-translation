"""Chapter III, 2.4 and 2.5. Reader of the original author's text and the notes."""
import re
from delta import apply


def revise(book):
    return apply(book,'r119')


def reader(book):
    a=book.index(r'\subsection{基本定理的一个推广}\hypertarget{heading:3:2.4}')
    b=book.index(r'\subsection{应用：丰沛性判据}',a)
    body=book[a:b].strip()
    assert body.count(r'\begin{tikzcd}')==2 and body.count(r'\tag{')==4
    assert body.count(r'\egapar{')+body.count(r'\egastatement{')==7
    body=re.sub(r'\\ega(?:statement\{([\d.]+)\}\{[^{}]+\}|par\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r119:3:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{para:[012]:[\d.]+\}\{([\d.]+)\}',r'\1',body)
    return r"""\raggedbottom
\setcounter{chapter}{3}
\setcounter{section}{2}
\setcounter{subsection}{3}
\markboth{第三章　凝聚层的上同调研究}{射影态射的上同调研究}
\interfootnotelinepenalty=10000
\hypertarget{orig:III.1:107}{}
"""+body.replace(r'\hyperlink{para:3:',r'\hyperlink{r119:3:')+'\n'
