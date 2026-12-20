"""EGA IV, mathematical verification and editorial notes."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r689')


def reader(book):
    pieces=[]
    for k in ["r689-58051"]:
        i=book.index('% begin '+k+'\n')
        pieces.append(book[i:book.index('% end '+k,i)].rstrip())
    body='\n'.join(pieces)
    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r689:row:'+(m[1] or m[2])+'}{}',body)
    body=body
    body=re.sub(r'\\hyperlink\{new:IV-\d+:[\d.]+\}\{([\d.]+)\}', r'\1',body)
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-11}
\markboth{第四章第三分册}{逐点问题中的局部单射}
\widowpenalty=10000\clubpenalty=10000
\interfootnotelinepenalty=10000

""" + body + r"""

"""
