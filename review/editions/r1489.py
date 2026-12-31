"""EGA IV.3, open morphisms and scheme fibres of the gluing along the exceptional curve."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1489')


def reader(book):
    a = book.index(r'（ii）在（\hyperlink{new:IV-12:12.1.1.5}', book.index(r'\egas{12.1.2}{注}'))
    b = book.index('% end r660', a)
    c = book.index(r'\egas{14.2.3}{命题}', b)
    d = book.index(r'\egas{14.2.4}{推论}', c)
    e = book.index(r'（ii）可以给出具有下列性质的态射', book.index(r'\egas{14.4.10}{注}', d))
    f = book.index(r'（iv）谢瓦莱判据', e)
    head = r"""\raggedbottom\let\cleardoublepage\clearpage
\markboth{第四章第三分册}{爆破的纤维和态射的开性}
\setcounter{chapter}{4}
\setcounter{section}{12}
\setcounter{subsection}{1}
\section*{（12.1.2）与（14.2.3）的两个例子}
\src{177}
\renewcommand{\newscope}{IV-12}
"""
    nxt = r"""\par\medskip
\setcounter{section}{14}
\setcounter{subsection}{2}
\src{202}
\renewcommand{\newscope}{IV-13-15}
"""
    last = r"""\clearpage
\section*{（14.4.10）的两项回引}
\setcounter{subsection}{4}
\src{215}
"""
    return (head + book[a:b].strip() + '\n' + nxt + book[c:d].rsplit(r'\Needspace',1)[0].strip()
            + '\n' + last + book[e:f].rsplit(r'\Needspace',1)[0].strip())
