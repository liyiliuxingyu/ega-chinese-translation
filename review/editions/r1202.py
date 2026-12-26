"""第四章（7.5.4，ii）纤维模作用环的逐点诺特性与对角点公式。"""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1202')


def reader(book):
    start = book.index('（ii）对有限型 $A$-模 $M$ 和有限型 $B$-模 $N$')
    body = book[start:book.index('\\Needspace{4\\baselineskip}\n\\noindent\\textit{以下接原文。}\\par\\nopagebreak[4]\n% end r1162', start)]
    ids = set(re.findall(r'\\ega[ps]\{([\d.]+)\}',body))
    body = re.sub(r'\\hyperlink\{new:IV-7:([\d.]+)\}',
                  lambda m: m[0].replace(r'\hyperlink',r'\ivProofLink') if m[1] in ids else m[0],body)
    return r"""\let\cleardoublepage\clearpage
\let\ivProofLink\hyperlink
\raggedbottom\clubpenalty=10000\widowpenalty=10000\interfootnotelinepenalty=10000
\renewcommand{\newscope}{IV-7}
\setcounter{chapter}{4}\setcounter{section}{7}\setcounter{subsection}{5}
\markboth{第四章第二分册}{作用环的局部环与对角点}
""" + body + '\n'
