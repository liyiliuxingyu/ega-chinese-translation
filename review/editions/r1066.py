"""第四章（13.3.3）经过指定点的分支与邻近的分支。"""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1066')


def reader(book):
    start = book.index('\\egas{13.3.3}{命题}')
    body = book[start:book.index('% end r1066', start)]
    ids = set(re.findall(r'\\ega[ps]\{([\d.]+)\}',body))
    body = re.sub(r'\\hyperlink\{new:IV-13-15:([\d.]+)\}',
                  lambda m: m[0].replace(r'\hyperlink',r'\ivProofLink') if m[1] in ids else m[0],body)
    return r"""\let\cleardoublepage\clearpage
\let\ivProofLink\hyperlink
\raggedbottom\clubpenalty=10000\widowpenalty=10000\interfootnotelinepenalty=10000
\renewcommand{\newscope}{IV-13-15}
\setcounter{chapter}{4}\setcounter{section}{13}\setcounter{subsection}{3}
\markboth{第四章第三分册}{等维性与邻近的分支}
""" + body + '\n'
