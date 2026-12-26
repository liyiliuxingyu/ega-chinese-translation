"""第四章（7.5.4，ii）纤维模在对角点完备化时的限制。"""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1206')


def reader(book):
    start = book.index('% begin r1206')
    body = book[start:book.index('% end r1206', start)]
    ids = set(re.findall(r'\\ega[ps]\{([\d.]+)\}',body))
    body = re.sub(r'\\hyperlink\{new:IV-7:([\d.]+)\}',
                  lambda m: m[0].replace(r'\hyperlink',r'\ivProofLink') if m[1] in ids else m[0],body)
    return r"""\let\cleardoublepage\clearpage
\let\ivProofLink\hyperlink
\raggedbottom\clubpenalty=10000\widowpenalty=10000\interfootnotelinepenalty=10000
\renewcommand{\newscope}{IV-7}
\setcounter{chapter}{4}\setcounter{section}{7}\setcounter{subsection}{5}
\markboth{第四章第二分册}{纤维模与两种完备化}
\noindent\textit{续 R1202。}记 $F=k(x)$、$K=k(y)$，$C=\OO_y\otimes_{\OO_x}F$，$\mathfrak c$ 为其极大理想。置 $D=C\otimes_F K$，$\Delta=\ker(D\to K,\ c\otimes a\mapsto\bar c a)$，$E=(M\otimes_A N)_y\otimes_{\OO_x}K$。\par
""" + body + '\n'
