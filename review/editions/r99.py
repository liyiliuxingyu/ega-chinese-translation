"""Chapitre III. Opening page and sections 1.1 to 1.3."""
import re
from delta import apply


def revise(book):
    return apply(book,'r99')


def reader(book):
    a=book.index(r'\chapter{凝聚层的上同调研究}\hypertarget{orig:III.1:81}')
    b=book.index('% ---- END c3_s01a.tex ----',a)
    body=book[a:b].strip()
    assert body.count(r'\begin{tikzcd}')==2 and body.count(r'\tag{')==23
    assert body.count(r'\egapar{')+body.count(r'\egastatement{')==20
    errata=[l for l in book.splitlines() if l.startswith(r'\typo{III，') and r'\hypertarget{errIIIA:3:1.' in l]
    assert len(errata)==2
    body+=r"""
\par\bigskip\Needspace{9\baselineskip}
\begingroup\small
\noindent\textbf{作者勘误。第三卷第二分册清单二 A 节选（连续页码 218）}\par
\newcommand{\typo}[2]{\par\smallskip\noindent\textbf{（#1）}\quad #2\par}
"""+'\n'.join(errata)+r'\endgroup'
    body=re.sub(r'\\ega(?:statement\{([\d.]+)\}\{[^{}]+\}|par\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r99:3:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{para:[012]:[\d.]+\}\{([\d.]+)\}',r'\1',body)
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\setcounter{chapter}{2}
\interfootnotelinepenalty=10000
"""+body.replace(r'\hyperlink{para:3:',r'\hyperlink{r99:3:')+'\n'
