"""第四章（7.5.8）任意第二剩余域下完备张量积约化或为整环的判据。"""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1182')


def reader(book):
    start = book.index('\\egas{7.5.7}{推论（Chevalley）}')
    body = book[start:book.index('% begin r542', start)]
    ids = set(re.findall(r'\\ega[ps]\{([\d.]+)\}',body))
    body = re.sub(r'\\hyperlink\{new:IV-7:([\d.]+)\}',
                  lambda m: m[0].replace(r'\hyperlink',r'\ivProofLink') if m[1] in ids else m[0],body)
    return r"""\let\cleardoublepage\clearpage
\let\ivProofLink\hyperlink
\raggedbottom\clubpenalty=10000\widowpenalty=10000\interfootnotelinepenalty=10000
\renewcommand{\newscope}{IV-7}
\setcounter{chapter}{4}\setcounter{section}{7}\setcounter{subsection}{5}
\markboth{第四章第二分册}{完备张量积的约化性与整性}
""" + body + '\n'
