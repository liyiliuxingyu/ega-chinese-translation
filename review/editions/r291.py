"""IV.1 Chapter 0, 19.7.1.4–5."""
import re
from delta import apply


def revise(book):
    return apply(book,'r291')


def reader(book):
    a=book.index(r'\egas{19.7.1.4}{引理}')
    b=book.index(r'\egap{19.7.1.6}',a)
    a=book.rindex(r'\src{',0,a)
    body=book[a:b].strip()
    assert body.count(r'\egap{')+body.count(r'\egas{')==2
    for phrase in (r'\egas{19.7.1.5}',r"以 $\alpha'$ 表示",'问题正在于'):
        assert body.count(phrase)==1
        body=body.replace(phrase,r'\newpage'+'\n'+phrase)
    assert body.count(r'\tag{')==0
    assert body.count(r'\begin{tikzcd}')==1
    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r291:0:'+(m[1] or m[2])+'}{}',body)
    return '\\raggedbottom\n'+r"""
\hypertarget{orig:IV.1:107}{}
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}
\setcounter{section}{19}
\setcounter{subsection}{7}
\markboth{第 0 章（续）　预备知识}{形式光滑代数与 Cohen 环}
\interfootnotelinepenalty=10000
"""+body.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r291:0:')+'\n'
