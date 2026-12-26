"""第四章（7.5.4，i、iv）几何约化、局部整与指定余维内的正则性。"""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1166')


def reader(book):
    start = book.index('\\egas{7.5.4}{注}')
    body = book[start:book.index('\\egas{7.5.6}{命题}', start)]
    ids = set(re.findall(r'\\ega[ps]\{([\d.]+)\}',body))
    body = re.sub(r'\\hyperlink\{new:IV-7:([\d.]+)\}',
                  lambda m: m[0].replace(r'\hyperlink',r'\ivProofLink') if m[1] in ids else m[0],body)
    return r"""\let\cleardoublepage\clearpage
\let\ivProofLink\hyperlink
\raggedbottom\clubpenalty=10000\widowpenalty=10000\interfootnotelinepenalty=10000
\renewcommand{\newscope}{IV-7}
\setcounter{chapter}{4}\setcounter{section}{7}\setcounter{subsection}{5}
\markboth{第四章第二分册}{由闭纤维推及所有纤维}
""" + body + '\n'
