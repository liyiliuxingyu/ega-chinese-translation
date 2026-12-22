"""第四章（11.9.11）任意平坦换底下分离性的逐点判据。"""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1018')


def reader(book):
    start = book.index('\\egas{11.9.10}{定理}')
    body = book[start:book.index('% end r1018', start)]
    ids = set(re.findall(r'\\ega[ps]\{([\d.]+)\}',body))
    body = re.sub(r'\\hyperlink\{new:IV-11:([\d.]+)\}',
                  lambda m: m[0].replace(r'\hyperlink',r'\ivProofLink') if m[1] in ids else m[0],body)
    return r"""\let\cleardoublepage\clearpage
\let\ivProofLink\hyperlink
\raggedbottom\clubpenalty=10000\widowpenalty=10000\interfootnotelinepenalty=10000
\renewcommand{\newscope}{IV-11}
\setcounter{chapter}{4}\setcounter{section}{11}\setcounter{subsection}{9}
\markboth{第四章第三分册}{平坦换底与分离族}
""" + body + '\n'
