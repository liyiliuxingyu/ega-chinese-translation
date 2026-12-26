"""第四章（4.5.20）文献 [38] 的注脚定位与闭点粘合的泛性质。"""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1218')


def reader(book):
    start = book.index('\\egas{4.5.19}{命题}')
    body = book[start:book.index('% end r1218', start)]
    ids = set(re.findall(r'\\ega[ps]\{([\d.]+)\}',body))
    body = re.sub(r'\\hyperlink\{new:IV-4:([\d.]+)\}',
                  lambda m: m[0].replace(r'\hyperlink',r'\ivProofLink') if m[1] in ids else m[0],body)
    return r"""\let\cleardoublepage\clearpage
\let\ivProofLink\hyperlink
\raggedbottom\clubpenalty=10000\widowpenalty=10000\interfootnotelinepenalty=10000
\renewcommand{\newscope}{IV-4}
\setcounter{chapter}{4}\setcounter{section}{4}\setcounter{subsection}{5}
\markboth{第四章第二分册}{沿两个闭点粘合实曲线}
""" + body + '\n'
