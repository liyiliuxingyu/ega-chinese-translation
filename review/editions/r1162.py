"""第四章（7.5.4，ii）纤维模的深度、余深度和张量积的诺特性。"""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1162')


def reader(book):
    start = book.index('\\egas{7.5.3}{例}')
    body = book[start:book.index('\\hypertarget{iv2:7.5.4:counter}', start)]
    ids = set(re.findall(r'\\ega[ps]\{([\d.]+)\}',body))
    body = re.sub(r'\\hyperlink\{new:IV-7:([\d.]+)\}',
                  lambda m: m[0].replace(r'\hyperlink',r'\ivProofLink') if m[1] in ids else m[0],body)
    return r"""\let\cleardoublepage\clearpage
\let\ivProofLink\hyperlink
\raggedbottom\clubpenalty=10000\widowpenalty=10000\interfootnotelinepenalty=10000
\renewcommand{\newscope}{IV-7}
\setcounter{chapter}{4}\setcounter{section}{7}\setcounter{subsection}{5}
\markboth{第四章第二分册}{纤维模的深度与余深度}
""" + body + '\n'
