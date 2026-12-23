"""第四章（21.12.14，iv）闭纤维条件不能推出条件（W）。"""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1154')


def reader(book):
    start = book.index('\\egas{21.12.14}{附注}')
    body = book[start:book.index('% begin r1150', start)]
    ids = set(re.findall(r'\\ega[ps]\{([\d.]+)\}',body))
    body = re.sub(r'\\hyperlink\{new:IV-21:([\d.]+)\}',
                  lambda m: m[0].replace(r'\hyperlink',r'\ivProofLink') if m[1] in ids else m[0],body)
    return r"""\let\cleardoublepage\clearpage
\let\ivProofLink\hyperlink
\raggedbottom\clubpenalty=10000\widowpenalty=10000\interfootnotelinepenalty=10000
\renewcommand{\newscope}{IV-21}
\setcounter{chapter}{4}\setcounter{section}{21}\setcounter{subsection}{12}
\markboth{第四章第四分册}{闭纤维与条件（W）}
""" + body + '\n'
