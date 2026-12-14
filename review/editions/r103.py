"""Chapter III, section 1.4. Include the author's erratum and the notes to section 6."""
import re
from delta import apply


def revise(book):
    return apply(book,'r103')


def reader(book):
    a=book.index(r'\subsection{应用于任意预概形的上同调}\hypertarget{heading:3:1.4}')
    b=book.index('% ---- END c3_s01b.tex ----',a)
    body=book[a:b].strip()
    assert body.count(r'\begin{tikzcd}')==5 and body.count(r'\tag{')==13
    assert body.count(r'\egapar{')+body.count(r'\egastatement{')==18
    errata=next(l[11:] for l in book.splitlines() if l.startswith(r'\errIII{25}'))
    notes=re.findall(r'\\hypertarget\{note:III:6\.[^{}]+\}\{\}(.+?)\\par$',book,re.M)
    assert len(notes)==3
    body+=r"""
\par\bigskip\Needspace{21\baselineskip}
\begingroup\small
\noindent\hypertarget{errIII:25}{}\textbf{作者勘误。第三卷第二分册清单二 B 第 25 项（连续页码 221）}\par
"""+errata+r"""
\par\medskip\noindent\textbf{第三章第 6 节的三处译者校记}\par
"""+'\n\\par\n'.join(notes)+r'\par\endgroup'
    body=re.sub(r'\\ega(?:statement\{([\d.]+)\}\{[^{}]+\}|par\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r103:3:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{para:[012]:[\d.]+\}\{([\d.]+)\}',r'\1',body)
    return r"""\raggedbottom
\setcounter{chapter}{3}
\setcounter{section}{1}
\setcounter{subsection}{3}
\markboth{第三章　凝聚层的上同调研究}{仿射概形的上同调}
\interfootnotelinepenalty=10000
\hypertarget{orig:III.1:89}{}
"""+body.replace(r'\hyperlink{para:3:',r'\hyperlink{r103:3:')+'\n'
