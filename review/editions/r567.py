"""EGA IV.1, 1.5.1 to 1.6.5."""
import re
from delta import apply


def revise(book):
    return apply(book,'r567')


def reader(book):
    a=book.index(r'\subsection{有限型态射}',book.index('% BEGIN continuations/v28_iv1_intro_1_2.tex'))
    b=book.index(r'% END continuations/v28_iv1_5_6.tex',a)

    body=book[a:b].strip()
    assert body.count(r'\egap{')+body.count(r'\egas{')==12
    assert body.count(r'\tag{')==0
    assert body.count(r'\begin{tikzcd}')==0

    for item in (r'\hypertarget{orig:IV.1:235}',r'\egas{1.6.4}'):
        body=body.replace(item,r'\newpage'+item)
    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r567:IV:'+(m[1] or m[2])+'}{}',body)
    return '\\raggedbottom\n'+r"""
\hypertarget{orig:IV.1:233}{}
\renewcommand{\newscope}{IV-1}
\setcounter{chapter}{4}
\setcounter{section}{1}
\setcounter{subsection}{4}
\markboth{第四章　概形与概形态射的局部研究}{相对有限性条件。预概形中的可构造集}
\interfootnotelinepenalty=10000
"""+body.replace(r'\hyperlink{new:IV-1:',r'\hyperlink{r567:IV:')+'\n'
