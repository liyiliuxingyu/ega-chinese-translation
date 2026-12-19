"""EGA V, preparatory manuscript and English witnesses."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r625')


def reader(book):
    pieces=[]
    for k in ["r625-83601"]:
        i=book.index('% begin '+k+'\n')
        pieces.append(book[i:book.index('% end '+k,i)].rstrip())
    body='\n'.join(pieces)
    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r625:row:'+(m[1] or m[2])+'}{}',body)
    body=body.replace(r'\hyperlink{new:V-L:',r'\hyperlink{r625:row:')
    body=body.replace(r'\hyperlink{new:V-L-depth:3.2}',r'\hyperlink{r625:row:3.2}')
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\setcounter{chapter}{5}
\renewcommand{\newscope}{V-L}
\markboth{第五章预备笔记}{无固定分支线性系的唯一性}
\widowpenalty=10000\clubpenalty=10000
\interfootnotelinepenalty=10000
\begingroup
\def\newscope{V-L}
\def\depth{\operatorname{depth}}
\def\Spec{\operatorname{Spec}}
\def\OO{\mathcal O}
\def\FF{\mathcal F}
\def\JJ{\mathcal J}
""" + body + r"""
\endgroup
"""
