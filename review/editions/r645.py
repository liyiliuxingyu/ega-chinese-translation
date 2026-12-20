"""EGA V, preparatory manuscript and English witnesses."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r645')


def reader(book):
    pieces=[]
    for k in ["r645-83887","r645-84238"]:
        i=book.index('% begin '+k+'\n')
        pieces.append(book[i:book.index('% end '+k,i)].rstrip())
    body='\n'.join(pieces)
    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r645:row:'+(m[1] or m[2])+'}{}',body)
    body=body.replace(r'\hyperlink{new:V-L:',r'\hyperlink{r645:row:')
    body=body.replace('% begin r645-84238',r"""\par\endgroup\clearpage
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
\markboth{第五章预备笔记}{格拉斯曼概形与完全线性系的手批}
\widowpenalty=10000\clubpenalty=10000
\interfootnotelinepenalty=10000
\begingroup
\def\newscope{V-L}
\def\Spec{\operatorname{Spec}}
\def\Hom{\operatorname{Hom}}
\def\Grass{\operatorname{Grass}}
\def\Div{\operatorname{Div}}
\def\OO{\mathcal O}
\def\FF{\mathcal F}
\def\HH{\mathcal{H}\!om}
\def\PP{\mathbf P}
""" + body + r"""
\endgroup
"""
