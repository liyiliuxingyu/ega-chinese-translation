"""第四章（15.5.1，i、ii）的点数与有理性。"""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1110')


def reader(book):
    start = book.index('\\egas{15.5.1}{命题}')
    body = book[start:book.index('% end r1110', start)]
    ids = set(re.findall(r'\\ega[ps]\{([\d.]+)\}',body))
    body = re.sub(r'\\hyperlink\{new:IV-13-15:([\d.]+)\}',
                  lambda m: m[0].replace(r'\hyperlink',r'\ivProofLink') if m[1] in ids else m[0],body)
    return r"""\let\cleardoublepage\clearpage
\let\ivProofLink\hyperlink
\raggedbottom\clubpenalty=10000\widowpenalty=10000\interfootnotelinepenalty=10000
\renewcommand{\newscope}{IV-13-15}
\setcounter{chapter}{4}\setcounter{section}{15}\setcounter{subsection}{5}
\markboth{第四章第三分册}{拟有限态射的几何点数}
""" + body + '\n'
