"""EGA IV.2, the Zariski lemma and the role of the Jacobson radical."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1477')


def reader(book):
    a = book.index(r'\egas{7.6.4}{定理')
    b = book.index('% end r542', a)
    head = r"""\raggedbottom\let\cleardoublepage\clearpage
\markboth{第四章第二分册}{半局部环完备化的约化性}
\setcounter{chapter}{4}
\setcounter{section}{7}
\setcounter{subsection}{6}
\section*{半局部环完备化的约化性}
\src{209--212}
\renewcommand{\newscope}{IV-7}
"""
    body = book[a:b].strip()
    key = r'\noindent\textbf{译者补证（普遍悬链时的逆命题'
    assert body.count(key) == 1
    return head + body.replace(key, '\\clearpage\n' + key)
