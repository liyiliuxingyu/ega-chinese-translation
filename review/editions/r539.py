"""EGA IV.1, Synopsis and introduction."""
import re
from delta import apply


def revise(book):
    return apply(book,'r539')


def reader(book):
    a=book.index(r'\setcounter{chapter}{3}',book.index('% BEGIN continuations/v28_iv1_intro_1_2.tex'))
    b=book.index(r'\section{相对有限性条件。预概形中的可构造集}',a)

    body=book[a:b].strip()
    assert body.count(r'\egap{')+body.count(r'\egas{')==0
    assert body.count(r'\tag{')==0
    assert body.count(r'\begin{tikzcd}')==0

    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r539:IV:'+(m[1] or m[2])+'}{}',body)
    return '\\raggedbottom\n'+r"""

\renewcommand{\newscope}{IV-1}
\setcounter{chapter}{4}
\setcounter{section}{0}
\setcounter{subsection}{0}
\markboth{第四章　概形与概形态射的局部研究}{提要及导言}
\interfootnotelinepenalty=10000
"""+body.replace(r'\hyperlink{new:IV-1:',r'\hyperlink{r539:IV:')+'\n'
