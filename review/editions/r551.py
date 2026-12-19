"""EGA IV.1, 1.2.5–1.2.9."""
import re
from delta import apply


def revise(book):
    return apply(book,'r551')


def reader(book):
    a=book.index(r'\egas{1.2.5}{命题}',book.index('% BEGIN continuations/v28_iv1_intro_1_2.tex'))
    b=book.index(r'% END continuations/v28_iv1_intro_1_2.tex',a)
    a=book.rindex(r'\src{',0,a)
    body=book[a:b].strip()
    assert body.count(r'\egap{')+body.count(r'\egas{')==5
    assert body.count(r'\tag{')==0
    assert body.count(r'\begin{tikzcd}')==0

    body=body.replace(r'\noindent\hypertarget{counter:IV:1.2.7}',r'\newpage\noindent\hypertarget{counter:IV:1.2.7}')
    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r551:IV:'+(m[1] or m[2])+'}{}',body)
    return '\\raggedbottom\n'+r"""
\hypertarget{orig:IV.1:227}{}
\renewcommand{\newscope}{IV-1}
\setcounter{chapter}{4}
\setcounter{section}{1}
\setcounter{subsection}{2}
\markboth{第四章　概形与概形态射的局部研究}{相对有限性条件。预概形中的可构造集}
\interfootnotelinepenalty=10000
"""+body.replace(r'\hyperlink{new:IV-1:',r'\hyperlink{r551:IV:')+'\n'
