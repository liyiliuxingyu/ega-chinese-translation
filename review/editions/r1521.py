"""EGA IV.4, finite generation in the regular sequence lemma and in the fibre criterion."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1521')


def reader(book):
    a=book.index(r'\egas{19.1.6}{推论}',book.index('% BEGIN section16-body.tex'))
    b=book.index(r'\egas{19.1.7}',a)
    c=book.index(r'\egas{19.2.4}{命题}',b)
    d=book.index(r'\egas{19.2.6}',c)
    head=r"""\raggedbottom\let\cleardoublepage\clearpage
\markboth{第四章第四分册}{正则理想与有限生成性}
\setcounter{chapter}{4}
\setcounter{section}{19}
\setcounter{subsection}{1}
\section*{正则理想与有限生成性}
\src{188--189}
\renewcommand{\newscope}{IV-19}
\providecommand{\idealK}{\mathfrak K}
"""
    second=r"""\clearpage
\markboth{第四章第四分册}{横截正则浸入}
\setcounter{subsection}{2}
\section*{横截正则浸入的判据}
\src{190--191}
"""
    return head+book[a:b].strip()+'\n'+second+book[c:d].strip()
