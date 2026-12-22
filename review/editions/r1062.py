"""第四章（13.2.10）逆命题与正规化上闭点的高度。"""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1062')


def reader(book):
    start = book.index('\\egas{13.2.10}{命题}')
    body = book[start:book.index('% end r1062', start)]
    ids = set(re.findall(r'\\ega[ps]\{([\d.]+)\}',body))
    body = re.sub(r'\\hyperlink\{new:IV-13-15:([\d.]+)\}',
                  lambda m: m[0].replace(r'\hyperlink',r'\ivProofLink') if m[1] in ids else m[0],body)
    return r"""\let\cleardoublepage\clearpage
\let\ivProofLink\hyperlink
\raggedbottom\clubpenalty=10000\widowpenalty=10000\interfootnotelinepenalty=10000
\renewcommand{\newscope}{IV-13-15}
\setcounter{chapter}{4}\setcounter{section}{13}\setcounter{subsection}{2}
\markboth{第四章第三分册}{正规化上闭点的高度}
""" + body + '\n'
