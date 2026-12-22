"""第四章（12.2.3，vi）几何约化纤维模的肯定情形。"""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1042')


def reader(book):
    start = book.index('（vi）在（\\hyperlink{new:IV-12:12.2.1}{12.2.1}，xi）中能否')
    body = book[start:book.index('% end r1042', start)]
    ids = set(re.findall(r'\\ega[ps]\{([\d.]+)\}',body))
    body = re.sub(r'\\hyperlink\{new:IV-12:([\d.]+)\}',
                  lambda m: m[0].replace(r'\hyperlink',r'\ivProofLink') if m[1] in ids else m[0],body)
    return r"""\let\cleardoublepage\clearpage
\let\ivProofLink\hyperlink
\raggedbottom\clubpenalty=10000\widowpenalty=10000\interfootnotelinepenalty=10000
\renewcommand{\newscope}{IV-12}
\setcounter{chapter}{4}\setcounter{section}{12}\setcounter{subsection}{2}
\markboth{第四章第三分册}{几何约化与总重数}
""" + body + '\n'
