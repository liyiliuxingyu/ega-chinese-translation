"""第四章（14.3.9，ii）普遍开点集与底空间的诺特性。"""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1142')


def reader(book):
    start = book.index('\\egas{14.3.8}{命题}')
    body = book[start:book.index('% end r1142', start)]
    ids = set(re.findall(r'\\ega[ps]\{([\d.]+)\}',body))
    body = re.sub(r'\\hyperlink\{new:IV-13-15:([\d.]+)\}',
                  lambda m: m[0].replace(r'\hyperlink',r'\ivProofLink') if m[1] in ids else m[0],body)
    return r"""\let\cleardoublepage\clearpage
\let\ivProofLink\hyperlink
\raggedbottom\clubpenalty=10000\widowpenalty=10000\interfootnotelinepenalty=10000
\renewcommand{\newscope}{IV-13-15}
\setcounter{chapter}{4}\setcounter{section}{14}\setcounter{subsection}{3}
\markboth{第四章第三分册}{普遍开点集的可构造性}
""" + body + '\n'
