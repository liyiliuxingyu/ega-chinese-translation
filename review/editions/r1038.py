"""第四章（11.8.1）与（15.2.2）任意约化底上的赋值判据。"""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1038')


def reader(book):
    start = book.index('\\egas{15.2.2}{定理}')
    body = book[start:book.index('\\egas{15.2.4}{注}', start)]
    ids = set(re.findall(r'\\ega[ps]\{([\d.]+)\}',body))
    body = re.sub(r'\\hyperlink\{new:IV-13-15:([\d.]+)\}',
                  lambda m: m[0].replace(r'\hyperlink',r'\ivProofLink') if m[1] in ids else m[0],body)
    return r"""\let\cleardoublepage\clearpage
\let\ivProofLink\hyperlink
\raggedbottom\clubpenalty=10000\widowpenalty=10000\interfootnotelinepenalty=10000
\renewcommand{\newscope}{IV-13-15}
\setcounter{chapter}{4}\setcounter{section}{15}\setcounter{subsection}{2}
\markboth{第四章第三分册}{约化底上的赋值判据}
""" + body + '\n'
