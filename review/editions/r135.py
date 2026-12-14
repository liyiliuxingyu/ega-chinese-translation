"""IV.1 opening leaves and preface, Chapter 0 section 14.1."""
import re
from delta import apply


def revise(book):
    return apply(book,'r135')


def reader(book):
    a=book.index(r'\head{第四卷第一分册的数字档案附页与原刊扉页}')
    b=book.index('% END backmatter/v28_iv1_front.tex',a)
    front=book[a:b].strip()
    assert front.count(r'\begin{tikzpicture}')==1
    a=book.index(r'\par\medskip\noindent\hypertarget{orig:IV.1:5}')
    b=book.index(r'\subsection{闭子集的余维数}',a)
    body=book[a:b].strip()
    assert body.count(r'\egap{')+body.count(r'\egas{')==12
    assert body.count(r'\tag{')==3 and body.count(r'\origfootnote{')==2
    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r135:0:'+(m[1] or m[2])+'}{}',body)
    return '\\raggedbottom\n'+front+r"""
\clearpage
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}
\markboth{第 0 章（续）　预备知识}{拓扑空间的组合维数}
\interfootnotelinepenalty=10000
"""+body.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r135:0:')+'\n'
