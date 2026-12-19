"""EGA IV.1, §1 and 1.1.1–1.1.4."""
import re
from delta import apply


def revise(book):
    return apply(book,'r543')


def reader(book):
    a=book.index(r'\section{相对有限性条件。预概形中的可构造集}',book.index('% BEGIN continuations/v28_iv1_intro_1_2.tex'))
    b=book.index(r'\egas{1.1.5}{命题}',a)

    body=book[a:b].strip()
    assert body.count(r'\egap{')+body.count(r'\egas{')==4
    assert body.count(r'\tag{')==0
    assert body.count(r'\begin{tikzcd}')==0

    body=body.replace(r'\egas{1.1.2}',r'\newpage\egas{1.1.2}')
    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r543:IV:'+(m[1] or m[2])+'}{}',body)
    return '\\raggedbottom\n'+r"""
\hypertarget{orig:IV.1:224}{}
\renewcommand{\newscope}{IV-1}
\setcounter{chapter}{4}
\setcounter{section}{0}
\setcounter{subsection}{0}
\markboth{第四章　概形与概形态射的局部研究}{相对有限性条件。预概形中的可构造集}
\interfootnotelinepenalty=10000
"""+body.replace(r'\hyperlink{new:IV-1:',r'\hyperlink{r543:IV:')+'\n'
