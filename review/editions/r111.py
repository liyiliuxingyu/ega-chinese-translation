"""Chapter III, 2.2 and 2.3.1, with Err. III 26 and 27."""
import re
from delta import apply


def revise(book):
    return apply(book,'r111')


def reader(book):
    a=book.index(r'\subsection{射影态射的基本定理}\hypertarget{heading:3:2.2}')
    b=book.index(r'\egastatement{2.3.2}{推论}',a)
    body=book[a:b].strip()
    c=book.index(r'\errIII{26}')
    d=book.index(r'\errIII{28}',c)
    err=book[c:d].strip()
    for n in ['26','27']:
        err=err.replace(r'\errIII{'+n+'}',r'\par\medskip\noindent\hypertarget{errIII:'+n+r'}{}\textbf{第 '+n+r' 项}\quad ')
    body+=r'\subsection*{作者勘误与增补（清单二 B）}'+err
    assert body.count(r'\begin{tikzcd}')==2 and body.count(r'\egastatement{')==6
    body=re.sub(r'\\egastatement\{([\d.]+)\}\{[^{}]+\}',
                lambda m:m[0]+r'\hypertarget{r111:3:'+m[1]+'}{}',body)
    body=re.sub(r'\\hyperlink\{para:[012]:[\d.]+\}\{([\d.]+)\}',r'\1',body)
    return r"""\raggedbottom
\setcounter{chapter}{3}
\setcounter{section}{2}
\setcounter{subsection}{1}
\markboth{第三章　凝聚层的上同调研究}{射影态射的上同调研究}
\interfootnotelinepenalty=10000
"""+body.replace(r'\hyperlink{para:3:',r'\hyperlink{r111:3:')+'\n'
