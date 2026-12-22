"""第四章（13.2.9）维数不等式两端之差。"""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1058')


def reader(book):
    start = book.index('\\egas{13.2.9}{推论}')
    body = book[start:book.index('% end r1058', start)]
    ids = set(re.findall(r'\\ega[ps]\{([\d.]+)\}',body))
    body = re.sub(r'\\hyperlink\{new:IV-13-15:([\d.]+)\}',
                  lambda m: m[0].replace(r'\hyperlink',r'\ivProofLink') if m[1] in ids else m[0],body)
    return r"""\let\cleardoublepage\clearpage
\let\ivProofLink\hyperlink
\raggedbottom\clubpenalty=10000\widowpenalty=10000\interfootnotelinepenalty=10000
\renewcommand{\newscope}{IV-13-15}
\setcounter{chapter}{4}\setcounter{section}{13}\setcounter{subsection}{2}
\markboth{第四章第三分册}{纤维上的维数不等式}
""" + body + '\n'
