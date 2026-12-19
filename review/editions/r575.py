"""EGA IV.1, 1.7.10 to 1.7.22."""
import re
from delta import apply


def revise(book):
    return apply(book,'r575')


def reader(book):
    a=book.index('\\egap{1.7.10}',book.index('% BEGIN continuations/v28_iv1_intro_1_2.tex'))
    b=book.index('\\subsection{有限表示态射与可构造集}',a)
    a=book.rindex(r'\src{',0,a)
    body=book[a:b].strip()
    assert body.count(r'\egap{')+body.count(r'\egas{')==13
    assert body.count(r'\tag{')==0
    assert body.count(r'\begin{tikzcd}')==0

    for item in (r'\egap{1.7.17}',):
        body=body.replace(item,r'\newpage '+item)

    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r575:IV:'+(m[1] or m[2])+'}{}',body)
    return '\\raggedbottom\n'+r"""
\hypertarget{orig:IV.1:237}{}
\renewcommand{\newscope}{IV-1}
\setcounter{chapter}{4}
\setcounter{section}{1}
\setcounter{subsection}{7}
\markboth{第四章　概形与概形态射的局部研究}{相对有限性条件。预概形中的可构造集}
\interfootnotelinepenalty=10000
"""+body.replace(r'\hyperlink{new:IV-1:',r'\hyperlink{r575:IV:')+'\n'
