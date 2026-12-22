"""第四章（18.5.16，i）亨泽尔对上有限平展覆盖的提升。"""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1146')


def reader(book):
    start = book.index('\\egas{18.5.14}{命题}')
    body = book[start:book.index('\\egas{18.5.17}{定理}', start)]
    ids = set(re.findall(r'\\ega[ps]\{([\d.]+)\}',body))
    body = re.sub(r'\\hyperlink\{new:IV-18:([\d.]+)\}',
                  lambda m: m[0].replace(r'\hyperlink',r'\ivProofLink') if m[1] in ids else m[0],body)
    return r"""\let\cleardoublepage\clearpage
\let\ivProofLink\hyperlink
\raggedbottom\clubpenalty=10000\widowpenalty=10000\interfootnotelinepenalty=10000
\renewcommand{\newscope}{IV-18}
\setcounter{chapter}{4}\setcounter{section}{18}\setcounter{subsection}{5}
\markboth{第四章第四分册}{亨泽尔对与有限平展覆盖}
""" + body + '\n'
