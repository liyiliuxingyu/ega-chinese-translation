"""EGA IV.4, differential modules over the entire closed fibre and the reference on flatness."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1501')


def reader(book):
    a=book.index(r'\egas{18.4.4}{引理}')
    b=book.index(r'\egas{18.4.6}',a)
    c=book.index(r'\egas{18.4.14}{推论}',b)
    d=book.index(r'\Needspace',c)
    head=r"""\raggedbottom\let\cleardoublepage\clearpage
\markboth{第四章第四分册}{单生成代数与微分模}
\setcounter{chapter}{4}
\setcounter{section}{18}
\setcounter{subsection}{4}
\section*{单生成代数与多项式的导数}
\src{118--120}
\renewcommand{\newscope}{IV-18}
"""
    second=r"""\clearpage
\markboth{第四章第四分册}{闭纤维的微分模}
\section*{有限代数的闭纤维}
\src{124--125}
"""
    return head + book[a:b].strip()+'\n'+second+book[c:d].strip()
