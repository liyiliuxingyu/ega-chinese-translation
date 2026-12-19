"""EGA IV.1, 1.1.5–1.2.4."""
import re
from delta import apply


def revise(book):
    return apply(book,'r547')


def reader(book):
    a=book.index(r'\egas{1.1.5}{命题}',book.index('% BEGIN continuations/v28_iv1_intro_1_2.tex'))
    b=book.index(r'\egas{1.2.5}{命题}',a)
    a=book.rindex(r'\src{',0,a)
    body=book[a:b].strip()
    assert body.count(r'\egap{')+body.count(r'\egas{')==6
    assert body.count(r'\tag{')==1
    assert body.count(r'\begin{tikzcd}')==2

    for key in ('1.2.2','1.2.3'):
        t=r'\egas{'+key+'}'
        body=body.replace(t,r'\newpage'+t)
    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r547:IV:'+(m[1] or m[2])+'}{}',body)
    return '\\raggedbottom\n'+r"""
\hypertarget{orig:IV.1:225}{}
\renewcommand{\newscope}{IV-1}
\setcounter{chapter}{4}
\setcounter{section}{1}
\setcounter{subsection}{1}
\markboth{第四章　概形与概形态射的局部研究}{相对有限性条件。预概形中的可构造集}
\interfootnotelinepenalty=10000
"""+body.replace(r'\hyperlink{new:IV-1:',r'\hyperlink{r547:IV:')+'\n'
