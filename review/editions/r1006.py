"""第四章（8.14.3）比较映射单射和满射的分别判据。"""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1006')


def reader(book):
    start = book.index('% begin r468')
    body = book[start:book.index('% end r1006', start)]
    ids = set(re.findall(r'\\ega[ps]\{([\d.]+)\}',body))
    body = re.sub(r'\\hyperlink\{new:IV-8:([\d.]+)\}',
                  lambda m: m[0].replace(r'\hyperlink',r'\ivProofLink') if m[1] in ids else m[0],body)
    return r"""\let\cleardoublepage\clearpage
\let\ivProofLink\hyperlink
\raggedbottom\clubpenalty=10000\widowpenalty=10000\interfootnotelinepenalty=10000
\renewcommand{\newscope}{IV-8}
\setcounter{chapter}{4}\setcounter{section}{8}\setcounter{subsection}{13}
\markboth{第四章第三分册}{比较映射的两项判据}
""" + body + '\n'
