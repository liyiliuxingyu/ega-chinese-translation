"""EGA IV, mathematical verification and editorial notes."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r693')


def reader(book):
    pieces=[]
    for k in ["r693-58053"]:
        i=book.index('% begin '+k+'\n')
        pieces.append(book[i:book.index('% end '+k,i)].rstrip())
    body='\n'.join(pieces)
    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r693:row:'+(m[1] or m[2])+'}{}',body)
    body=body
    body=re.sub(r'\\hyperlink\{new:IV-\d+:[\d.]+\}\{([\d.]+)\}', r'\1',body)
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-11}
\markboth{第四章第三分册}{相伴分次的逐点平坦性}
\widowpenalty=10000\clubpenalty=10000
\interfootnotelinepenalty=10000
\noindent{\small 第四章第三分册原印第 132 页（11.2.10）补证续篇。\href{https://github.com/liyiliuxingyu/ega-chinese-translation/blob/main/review/pdf/r689.pdf}{前篇}给出末段所用的局部单射引理。}\par
""" + body + r"""

"""
