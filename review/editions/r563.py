"""EGA IV.1, 1.4.4 to 1.4.7.1."""
import re
from delta import apply


def revise(book):
    return apply(book,'r563')


def reader(book):
    a=book.index(r'\egas{1.4.4}{命题}',book.index('% BEGIN continuations/v28_iv1_intro_1_2.tex'))
    b=book.index(r'% END continuations/v28_iv1_3_4.tex',a)
    a=book.rindex(r'\src{',0,a)
    body=book[a:b].strip()
    assert body.count(r'\egap{')+body.count(r'\egas{')==6
    assert body.count(r'\tag{')==0
    assert body.count(r'\begin{tikzcd}')==0

    for n in ('1.4.5','1.4.7'):
        item=r'\egas{'+n+'}'
        body=body.replace(item,r'\newpage'+item)
    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r563:IV:'+(m[1] or m[2])+'}{}',body)
    return '\\raggedbottom\n'+r"""
\hypertarget{orig:IV.1:232}{}
\renewcommand{\newscope}{IV-1}
\setcounter{chapter}{4}
\setcounter{section}{1}
\setcounter{subsection}{4}
\markboth{第四章　概形与概形态射的局部研究}{相对有限性条件。预概形中的可构造集}
\interfootnotelinepenalty=10000
"""+body.replace(r'\hyperlink{new:IV-1:',r'\hyperlink{r563:IV:')+'\n'
