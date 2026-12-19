"""IV.1 Chapter 0, 23.2.7–23.2.7.1."""
import re
from delta import apply


def revise(book):
    return apply(book,'r531')


def reader(book):
    a=book.index(r'\egas{23.2.7}{命题（Y. Mori）}')
    b=book.index(r'\egas{23.2.8}{注}',a)
    a=book.rindex(r'\src{',0,a)
    body=book[a:b].strip()
    assert body.count(r'\egap{')+body.count(r'\egas{')==2
    assert body.count(r'\tag{')==0
    assert body.count(r'\begin{tikzcd}')==0

    body=body.replace('引理既已证明',r'\newpage 引理既已证明')
    body=body.replace(r'\noindent\textbf{译者补证。}',r'\newpage\noindent\textbf{译者补证。}')
    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r531:0:'+(m[1] or m[2])+'}{}',body)
    return '\\raggedbottom\n'+r"""
\hypertarget{orig:IV.1:219}{}
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}
\setcounter{section}{23}
\setcounter{subsection}{2}
\markboth{第 0 章（续）　预备知识}{日本环}
\interfootnotelinepenalty=10000
"""+body.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r531:0:')+'\n'
