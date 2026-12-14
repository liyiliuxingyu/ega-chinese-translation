"""IV.1 Chapter 0 sections 15.1.1 to 15.1.12."""
import re
from delta import apply


def revise(book):
    return apply(book,'r143')


def reader(book):
    a=book.index(r'\section{\texorpdfstring{$M$}{M}-正则序列与 ')
    b=book.index(r'\egas{15.1.13}{命题}',a)
    body=book[a:b].strip()
    assert body.count(r'\egap{')+body.count(r'\egas{')==12
    assert body.count(r'\tag{')==8
    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r143:0:'+(m[1] or m[2])+'}{}',body)
    return '\\raggedbottom\n'+r"""
\hypertarget{orig:IV.1:12}{}
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}
\setcounter{section}{14}
\markboth{第 0 章（续）　预备知识}{正则序列与拟正则序列}
\interfootnotelinepenalty=10000
"""+body.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r143:0:')+'\n'
