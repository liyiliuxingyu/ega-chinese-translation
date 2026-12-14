"""IV 20.3.11–13. The domain under a flat map and an fpqc counterexample."""
from delta import apply
import re


def revise(book):
    return apply(book,'r157')


def reader(book):
    a=book.index(r'\subsection{伪态射的复合}\label{toc:iv4:59}')
    defs=book[book.index(r'\begingroup',a):book.index(r'\egap{20.3.1}',a)]
    i=book.index(r'\egas{20.3.11}',a)
    body=book[i:book.index(r'\endgroup',i)]
    assert body.count(r'\egas{')==3 and body.count(r'\tag{')==1
    body=re.sub(r'\\egas\{(20\.3\.1[123])\}\{(?:命题|注记|推论)\}',
                lambda m:m[0]+r'\hypertarget{r157:'+m[1]+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:IV-20:(20\.3\.1[123])\}',lambda m:r'\hyperlink{r157:'+m[1]+'}',body)
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-20}
\markboth{第四章第四分册}{平坦换底下的定义域}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(242,245))+r"""}\par
\hypertarget{orig:IV4:242}{}
\subsection*{20.3\quad 伪态射的复合（续）}
""" + defs + body + r'\endgroup'
