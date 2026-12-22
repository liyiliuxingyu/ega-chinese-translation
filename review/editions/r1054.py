"""第四章（10.4.14，ii）正则概形上满的根式双有理自态射。"""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1054')


def reader(book):
    start = book.index('\\egas{10.4.14}{注}')
    body = book[start:book.index('% end r1054', start)]
    ids = set(re.findall(r'\\ega[ps]\{([\d.]+)\}',body))
    body = re.sub(r'\\hyperlink\{new:IV-10:([\d.]+)\}',
                  lambda m: m[0].replace(r'\hyperlink',r'\ivProofLink') if m[1] in ids else m[0],body)
    return r"""\let\cleardoublepage\clearpage
\let\ivProofLink\hyperlink
\raggedbottom\clubpenalty=10000\widowpenalty=10000\interfootnotelinepenalty=10000
\renewcommand{\newscope}{IV-10}
\setcounter{chapter}{4}\setcounter{section}{10}\setcounter{subsection}{4}
\markboth{第四章第三分册}{满的根式双有理自态射}
""" + body + '\n'
