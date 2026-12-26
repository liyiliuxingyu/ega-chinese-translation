"""第四章（7.5.4，i）、（7.5.8）可分中间域满足有限扩域生成条件时的纤维与完备张量积。"""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1174')


def reader(book):
    start = book.index('\\egas{7.5.6}{命题}')
    body = book[start:book.index('% begin r542', start)]
    ids = set(re.findall(r'\\ega[ps]\{([\d.]+)\}',body))
    body = re.sub(r'\\hyperlink\{new:IV-7:([\d.]+)\}',
                  lambda m: m[0].replace(r'\hyperlink',r'\ivProofLink') if m[1] in ids else m[0],body)
    return r"""\let\cleardoublepage\clearpage
\let\ivProofLink\hyperlink
\raggedbottom\clubpenalty=10000\widowpenalty=10000\interfootnotelinepenalty=10000
\renewcommand{\newscope}{IV-7}
\setcounter{chapter}{4}\setcounter{section}{7}\setcounter{subsection}{5}
\markboth{第四章第二分册}{可分中间域与完备张量积}
""" + body + '\n'
