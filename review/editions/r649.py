"""EGA V, preparatory manuscript and English witnesses."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r649')


def reader(book):
    pieces=[]
    for k in ["r649-83904"]:
        i=book.index('% begin '+k+'\n')
        pieces.append(book[i:book.index('% end '+k,i)].rstrip())
    body='\n'.join(pieces)
    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r649:row:'+(m[1] or m[2])+'}{}',body)
    body=body.replace(r'\hyperlink{new:V-L:',r'\hyperlink{r649:row:')

    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\setcounter{chapter}{5}
\renewcommand{\newscope}{V-L}
\markboth{第五章预备笔记}{相伴素循环上的诱导除子}
\widowpenalty=10000\clubpenalty=10000
\interfootnotelinepenalty=10000
\begingroup
\def\newscope{V-L}
\def\Spec{\operatorname{Spec}}
\def\Aut{\operatorname{Aut}}
\def\Div{\operatorname{Div}}
\def\OO{\mathcal O}
\def\PP{\mathbf P}
""" + body + r"""
\endgroup
"""
