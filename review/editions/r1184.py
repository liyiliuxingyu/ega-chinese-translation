"""致迪厄多内的信与深度判据。"""
from delta import apply
import re

def revise(book):
    return apply(book,'r1184')

def reader(book):
    a=book.index(r'% begin r677-84101')
    b=book.index(r'% end r677-84101',a)
    body=book[a:b].strip()
    body=body.replace(r'\par\medskip\Needspace{8\baselineskip}\noindent\textbf{译者复核',r'\clearpage\noindent\textbf{译者复核')
    body=body.replace(r'\setlength{\itemsep}{1pt}\setlength{\topsep}{4pt}',r'\setlength{\itemsep}{0pt}\setlength{\topsep}{2pt}')
    assert body.count(r'\begingroup')==body.count(r'\endgroup')
    assert len(re.findall(r'\\ega[sp]\{',body))==0
    nums=set(re.findall(r'\\ega[sp]\{([\d.]+)\}',body))
    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
           lambda m:m[0]+r'\hypertarget{r1184:row:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:V-L-letter:([\d.]+)\}',
           lambda m:r'\hyperlink{r1184:row:'+m[1]+'}' if m[1] in nums else m[0],body)
    return r"""\let\cleardoublepage\clearpage
\raggedbottom\setcounter{chapter}{5}
\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000
\renewcommand{\newscope}{V-L-letter}
\markboth{第五章　第四篇}{致迪厄多内的信与深度判据}

\begingroup
\def\MM{\mathscr M}\def\EE{\mathscr E}\def\Pic{\operatorname{Pic}}\def\Sym{\operatorname{Sym}}
\def\Proj{\operatorname{Proj}}\def\Spec{\operatorname{Spec}}\def\Hom{\operatorname{Hom}}
\def\Aut{\operatorname{Aut}}\def\End{\operatorname{End}}\def\Div{\operatorname{Div}}
\def\OO{\mathcal O}\def\LL{\mathcal L}\def\NN{\mathcal N}
\def\pr{\operatorname{pr}}\def\Supp{\operatorname{Supp}}
\def\Ass{\operatorname{Ass}}\def\Spec{\operatorname{Spec}}
\def\PP{\mathbf P}\def\Ens{\operatorname{Ens}}\def\FF{\mathcal F}
\def\JJ{\mathcal J}\def\depth{\operatorname{depth}}
\def\Grass{\operatorname{Grass}}\def\HH{\mathcal{H}\!om}
\def\m{\mathfrak m}\def\unread{\ensuremath{[\![}\mbox{未辨}\ensuremath{]\!]}}
""" + body + '\n' + r'\endgroup' + '\n'
