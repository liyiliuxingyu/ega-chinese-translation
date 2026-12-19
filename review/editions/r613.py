"""EGA V, preparatory manuscript and English witnesses."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r613')


def reader(book):
    pieces=[]
    for k in ["r613-83407","r613-84194"]:
        i=book.index('% begin '+k+'\n')
        pieces.append(book[i:book.index('% end '+k,i)].rstrip())
    body='\n'.join(pieces)
    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r613:row:'+(m[1] or m[2])+'}{}',body)
    body=body.replace(r'\hyperlink{new:V-L:',r'\hyperlink{r613:row:')
    body=body.replace('% begin r613-84194',r"""\par\endgroup
\begingroup
\def\newscope{V-D}
\def\OO{\mathcal O}
\def\LL{\mathcal L}
\def\NN{\mathcal N}
\def\PP{\mathbf P}
\def\Div{\operatorname{Div}}
\def\Sym{\operatorname{Sym}}
\def\pr{\operatorname{pr}}
\def\unread{\ensuremath{[\![}\mbox{未辨}\ensuremath{]\!]}}
\par\medskip
""")
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\setcounter{chapter}{5}
\renewcommand{\newscope}{V-L}
\markboth{第五章预备笔记}{除子族的固定点与转置}
\widowpenalty=10000\clubpenalty=10000
\interfootnotelinepenalty=10000
\begingroup
\def\newscope{V-L}
\def\Div{\operatorname{Div}}
\def\pr{\operatorname{pr}}
\def\Supp{\operatorname{Supp}}
\def\Ass{\operatorname{Ass}}
\def\Spec{\operatorname{Spec}}
\def\OO{\mathcal O}
""" + body + r"""
\endgroup
"""
