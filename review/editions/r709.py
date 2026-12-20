"""EGA IV, mathematical verification and editorial notes."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r709')


def reader(book):
    pieces=[]
    for k in ["r709-67674"]:
        i=book.index('% begin '+k+'\n')
        pieces.append(book[i:book.index('% end '+k,i)].rstrip())
    body='\n'.join(pieces)
    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r709:row:'+(m[1] or m[2])+'}{}',body)
    body=body
    body=body[:body.index(r'\par\noindent\textit{译者补证（ii')].rstrip()
    body=re.sub(r'\\hyperlink\{new:IV-\d+:[\d.]+\}\{([\d.]+)\}', r'\1',body)
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-18}
\markboth{第四章第四分册}{不能从完备化下降的二次平展覆盖}
\widowpenalty=10000\clubpenalty=10000
\interfootnotelinepenalty=10000

""" + body + r"""

"""
