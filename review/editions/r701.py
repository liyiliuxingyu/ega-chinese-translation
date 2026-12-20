"""EGA IV, mathematical verification and editorial notes."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r701')


def reader(book):
    pieces=[]
    for k in ["r701-48961"]:
        i=book.index('% begin '+k+'\n')
        pieces.append(book[i:book.index('% end '+k,i)].rstrip())
    body='\n'.join(pieces)
    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r701:row:'+(m[1] or m[2])+'}{}',body)
    body=body
    body=book[book.index(r'\egas{5.11.7}',book.index(r'\chapter{概形与概形态射的局部研究}')):book.index('% end r701-48961')]
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-5}
\markboth{第四章第二分册}{两种凝聚性判据的反例}
\widowpenalty=10000\clubpenalty=10000
\interfootnotelinepenalty=10000

""" + body + r"""

"""
