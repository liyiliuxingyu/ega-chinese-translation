"""第四章（11.3.12）一次取有限个系数的另证。"""
import re
from delta import apply


def revise(book):
    return apply(book, 'r998')


def reader(book):
    a = book.index(r'\egas{11.3.1}{定理}')
    b = book.index('% begin r592')
    body = (book[a:book.index(r'\Needspace{5\baselineskip}'+'\n'+r'\egas{11.3.3}', a)]
            + '\n' + book[b:book.index('% end r998', b)])
    ids = set(re.findall(r'\\ega[ps]\{([\d.]+)\}', body))
    body = re.sub(r'\\hyperlink\{new:IV-11:([\d.]+)\}',
                  lambda m: (m[0].replace(r'\hyperlink',r'\ivProofLink')
                             if m[1] in ids else m[0]), body)
    return r"""\let\cleardoublepage\clearpage
\let\ivProofLink\hyperlink
\raggedbottom\clubpenalty=10000\widowpenalty=10000\interfootnotelinepenalty=10000
\renewcommand{\newscope}{IV-11}
\setcounter{chapter}{4}\setcounter{section}{11}\setcounter{subsection}{3}
\markboth{第四章第三分册}{逐纤维平坦性判据}
""" + body + '\n'
