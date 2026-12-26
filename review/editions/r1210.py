"""第四章（21.14.4，iv）与 Seshadri 关于乘积上除子的证明。"""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1210')


def reader(book):
    start = book.index('\\hypertarget{orig:IV4:329}{}（iv）')
    body = book[start:book.index('% end r1210', start)]
    ids = set(re.findall(r'\\ega[ps]\{([\d.]+)\}',body))
    body = re.sub(r'\\hyperlink\{new:IV-21:([\d.]+)\}',
                  lambda m: m[0].replace(r'\hyperlink',r'\ivProofLink') if m[1] in ids else m[0],body)
    return r"""\let\cleardoublepage\clearpage
\let\ivProofLink\hyperlink
\raggedbottom\clubpenalty=10000\widowpenalty=10000\interfootnotelinepenalty=10000
\renewcommand{\newscope}{IV-21}
\setcounter{chapter}{4}\setcounter{section}{21}\setcounter{subsection}{14}
\markboth{第四章第四分册}{乘积上的除子与旁析因性}
""" + body + '\n'
