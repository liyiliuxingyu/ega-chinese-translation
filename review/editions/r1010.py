"""第四章（9.4.9）任意纤维上逐茎挠与无挠的可构造性。"""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1010')


def reader(book):
    start = book.index('\\egas{9.4.9}{注}')
    body = book[start:book.index('% end r1010', start)]
    ids = set(re.findall(r'\\ega[ps]\{([\d.]+)\}',body))
    body = re.sub(r'\\hyperlink\{new:IV-9:([\d.]+)\}',
                  lambda m: m[0].replace(r'\hyperlink',r'\ivProofLink') if m[1] in ids else m[0],body)
    return r"""\let\cleardoublepage\clearpage
\let\ivProofLink\hyperlink
\raggedbottom\clubpenalty=10000\widowpenalty=10000\interfootnotelinepenalty=10000
\renewcommand{\newscope}{IV-9}
\setcounter{chapter}{4}\setcounter{section}{9}\setcounter{subsection}{4}
\markboth{第四章第三分册}{纤维上的挠与无挠}
""" + body + '\n'
