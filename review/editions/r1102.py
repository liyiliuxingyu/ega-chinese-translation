"""第四章（15.7.9）至（15.7.11）的有限型假设。"""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1102')


def reader(book):
    start = book.index('\\egas{15.7.10}{推论}')
    body = book[start:book.index('% end r1102', start)]
    ids = set(re.findall(r'\\ega[ps]\{([\d.]+)\}',body))
    body = re.sub(r'\\hyperlink\{new:IV-13-15:([\d.]+)\}',
                  lambda m: m[0].replace(r'\hyperlink',r'\ivProofLink') if m[1] in ids else m[0],body)
    return r"""\let\cleardoublepage\clearpage
\let\ivProofLink\hyperlink
\raggedbottom\clubpenalty=10000\widowpenalty=10000\interfootnotelinepenalty=10000
\renewcommand{\newscope}{IV-13-15}
\setcounter{chapter}{4}\setcounter{section}{15}\setcounter{subsection}{7}
\markboth{第四章第三分册}{几何连通分支的固有性}
""" + body + '\n'
