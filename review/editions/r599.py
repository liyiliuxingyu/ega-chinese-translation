"""EGA IV.1, 1.10.1 to 1.10.4."""
import re
from delta import apply


def revise(book):
    return apply(book,'r599')


def reader(book):
    a=book.index('\\subsection{对开态射的应用}',book.index('% BEGIN continuations/v28_iv1_intro_1_2.tex'))
    b=book.index('% END continuations/v28_iv1_10.tex',a)

    body=book[a:b].strip()
    assert body.count(r'\egap{')+body.count(r'\egas{')==4
    assert body.count(r'\tag{')==0
    assert body.count(r'\begin{tikzcd}')==0

    for item in (r'\egas{1.10.3}',r'\egas{1.10.4}'):
        body=body.replace(item,r'\newpage '+item)

    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r599:IV:'+(m[1] or m[2])+'}{}',body)
    return '\\raggedbottom\n'+r"""

\renewcommand{\newscope}{IV-1}
\setcounter{chapter}{4}
\setcounter{section}{1}
\setcounter{subsection}{9}
\markboth{第四章　概形与概形态射的局部研究}{相对有限性条件。预概形中的可构造集}
\interfootnotelinepenalty=10000
"""+body.replace(r'\hyperlink{new:IV-1:',r'\hyperlink{r599:IV:')+'\n'
