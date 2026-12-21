"""第四章（8.13.6）的两个群概形猜想。"""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1002')


def reader(book):
    start = book.index('% begin r464')
    body = book[start:book.index('% end r1002', start)]
    ids = set(re.findall(r'\\ega[ps]\{([\d.]+)\}',body))
    body = re.sub(r'\\hyperlink\{new:IV-8:([\d.]+)\}',
                  lambda m: m[0].replace(r'\hyperlink',r'\ivProofLink') if m[1] in ids else m[0],body)
    return r"""\let\cleardoublepage\clearpage
\let\ivProofLink\hyperlink
\raggedbottom\clubpenalty=10000\widowpenalty=10000\interfootnotelinepenalty=10000
\renewcommand{\newscope}{IV-8}
\setcounter{chapter}{4}\setcounter{section}{8}\setcounter{subsection}{12}
\markboth{第四章第三分册}{用 pro-对象表述}
""" + body + '\n'
