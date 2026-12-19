"""EGA IV.1, 1.8.1 to 1.8.5.1."""
import re
from delta import apply


def revise(book):
    return apply(book,'r579')


def reader(book):
    a=book.index('\\subsection{有限表示态射与可构造集}',book.index('% BEGIN continuations/v28_iv1_intro_1_2.tex'))
    b=book.index('\\egas{1.8.6}{推论}',a)

    body=book[a:b].strip()
    assert body.count(r'\egap{')+body.count(r'\egas{')==8
    assert body.count(r'\tag{')==0
    assert body.count(r'\begin{tikzcd}')==0

    for item in ('这时 $Z$ 是有限个','这里应用此引理',r'\egas{1.8.5.1}'):
        body=body.replace(item,r'\newpage '+item)

    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r579:IV:'+(m[1] or m[2])+'}{}',body)
    return '\\raggedbottom\n'+r"""

\renewcommand{\newscope}{IV-1}
\setcounter{chapter}{4}
\setcounter{section}{1}
\setcounter{subsection}{7}
\markboth{第四章　概形与概形态射的局部研究}{相对有限性条件。预概形中的可构造集}
\interfootnotelinepenalty=10000
"""+body.replace(r'\hyperlink{new:IV-1:',r'\hyperlink{r579:IV:')+'\n'
