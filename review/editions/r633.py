"""EGA V, preparatory manuscript and English witnesses."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r633')


def reader(book):
    pieces=[]
    for k in ["r633-83741","r633-83768","r633-84216"]:
        i=book.index('% begin '+k+'\n')
        pieces.append(book[i:book.index('% end '+k,i)].rstrip())
    body='\n'.join(pieces)
    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r633:row:'+(m[1] or m[2])+'}{}',body)
    body=body.replace(r'\hyperlink{new:V-L:',r'\hyperlink{r633:row:')
    body=body.replace('% begin r633-84216',r"""\par\endgroup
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
\par\small
""")
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\setcounter{chapter}{5}
\renewcommand{\newscope}{V-L}
\markboth{第五章预备笔记}{可逆模与有效除子的延拓}
\widowpenalty=10000\clubpenalty=10000
\interfootnotelinepenalty=10000
\begingroup
\def\newscope{V-L}
\def\depth{\operatorname{depth}}
\def\Spec{\operatorname{Spec}}
\def\Ass{\operatorname{Ass}}
\def\OO{\mathcal O}
\def\FF{\mathcal F}
\def\JJ{\mathcal J}
""" + body + r"""
\endgroup
"""
