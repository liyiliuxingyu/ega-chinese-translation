"""EGA IV.1, 1.9.1 to 1.9.3.2."""
import re
from delta import apply


def revise(book):
    return apply(book,'r587')


def reader(book):
    a=book.index('\\subsection{pro-可构造集与 ind-可构造集}',book.index('% BEGIN continuations/v28_iv1_intro_1_2.tex'))
    b=book.index('\\egas{1.9.4}{定义}',a)

    body=book[a:b].strip()
    assert body.count(r'\egap{')+body.count(r'\egas{')==5
    assert body.count(r'\tag{')==1
    assert body.count(r'\begin{tikzcd}')==0

    for item in (r'\egas{1.9.3}','现在注意，',r'\egas{1.9.3.2}',):
        body=body.replace(item,r'\newpage '+item)

    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r587:IV:'+(m[1] or m[2])+'}{}',body)
    return '\\raggedbottom\n'+r"""
\hypertarget{orig:IV.1:241}{}
\renewcommand{\newscope}{IV-1}
\setcounter{chapter}{4}
\setcounter{section}{1}
\setcounter{subsection}{8}
\markboth{第四章　概形与概形态射的局部研究}{相对有限性条件。预概形中的可构造集}
\interfootnotelinepenalty=10000
"""+body.replace(r'\hyperlink{new:IV-1:',r'\hyperlink{r587:IV:')+'\n'
