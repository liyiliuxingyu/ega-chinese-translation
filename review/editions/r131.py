"""Chapter III, 3.3 and 3.4, through the end of section 3."""
import re
from delta import apply


def revise(book):
    return apply(book,'r131')


def reader(book):
    a=book.index(r'\subsection{有限性定理的推广（通常概形）}\hypertarget{heading:3:3.3}')
    b=book.index('% ---- END c3_s03.tex ----',a)
    body=book[a:b].strip()
    assert body.count(r'\begin{tikzcd}')==1 and body.count(r'\tag{')==10
    assert body.count(r'\egapar{')+body.count(r'\egastatement{')==8
    body=re.sub(r'\\ega(?:statement\{([\d.]+)\}\{[^{}]+\}|par\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r131:3:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{para:[012]:[\d.]+\}\{([\d.]+)\}',r'\1',body)
    return r"""\raggedbottom
\setcounter{chapter}{3}
\setcounter{section}{3}
\setcounter{subsection}{2}
\markboth{第三章　凝聚层的上同调研究}{固有态射的有限性定理}
\interfootnotelinepenalty=10000
\hypertarget{orig:III.1:118}{}
"""+body.replace(r'\hyperlink{para:3:',r'\hyperlink{r131:3:')+'\n'
