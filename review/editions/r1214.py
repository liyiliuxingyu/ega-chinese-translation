"""第四章（2.7.3，ii）两仿射开集的限制及广中待刊文献辨析。"""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1214')


def reader(book):
    start = book.index('\\egas{2.7.3}{注}')
    body = book[start:book.index('% end r1214', start)]
    ids = set(re.findall(r'\\ega[ps]\{([\d.]+)\}',body))
    body = re.sub(r'\\hyperlink\{new:IV-2:([\d.]+)\}',
                  lambda m: m[0].replace(r'\hyperlink',r'\ivProofLink') if m[1] in ids else m[0],body)
    return r"""\let\cleardoublepage\clearpage
\let\ivProofLink\hyperlink
\raggedbottom\clubpenalty=10000\widowpenalty=10000\interfootnotelinepenalty=10000
\renewcommand{\newscope}{IV-2}
\setcounter{chapter}{4}\setcounter{section}{2}\setcounter{subsection}{7}
\markboth{第四章第二分册}{两仿射开集与射影性}
""" + body + '\n'
