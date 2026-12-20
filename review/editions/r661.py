"""EGA V, preparatory manuscript and English witnesses."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r661')


def reader(book):
    pieces=[]
    for k in ["r661-83995"]:
        i=book.index('% begin '+k+'\n')
        pieces.append(book[i:book.index('% end '+k,i)].rstrip())
    body='\n'.join(pieces)
    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r661:row:'+(m[1] or m[2])+'}{}',body)
    body=body.replace(r'\hyperlink{new:V-L:',r'\hyperlink{r661:row:')

    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\setcounter{chapter}{5}
\renewcommand{\newscope}{V-L}
\markboth{第五章预备笔记}{除子族及态射函子的切空间}
\widowpenalty=10000\clubpenalty=10000
\interfootnotelinepenalty=10000
\begingroup
\def\newscope{V-L}
\def\Spec{\operatorname{Spec}}
\def\Aut{\operatorname{Aut}}
\def\Div{\operatorname{Div}}
\def\OO{\mathcal O}
\def\PP{\mathbf P}
\def\m{\mathfrak m}
\def\Hom{\operatorname{Hom}}
""" + body + r"""
\endgroup
"""
