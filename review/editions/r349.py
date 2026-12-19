"""平展态射补论与一种范畴等价"""
from delta import apply
import re


def revise(book):
    return apply(book,'r349')


def reader(book):
    i=book.index(r'\section[平展态射补论。亨泽尔局部环与严格局部环]')
    body=book[i:book.index(r'\subsection{平展覆盖}',i)]
    assert body.count(r'\egas{')==3 and body.count(r'\egap{')==0
    assert body.count(r'\tag{')==1 and body.count(r'\begin{tikzcd}')==1
    body=re.sub(r'\\ega[ps]\{(18\.\d+\.[\d.]+)\}(?:\{[^{}]*\})?',lambda m:m[0]+r'\hypertarget{r349:'+m[1]+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:IV-18:(18\.1\.[1-3])\}',lambda m:r'\hyperlink{r349:'+m[1]+'}',body)
    body=body.replace(r'\section[平展态射补论。亨泽尔局部环与严格局部环]{平展态射补论\\亨泽尔局部环与严格局部环}\label{toc:iv4:32}',r'\section*{§ 18\quad 平展态射补论\\亨泽尔局部环与严格局部环}')
    body=body.replace(r'\subsection{一种值得注意的范畴等价}\label{toc:iv4:33}',r'\subsection*{18.1\quad 一种值得注意的范畴等价}')
    return r"""\setcounter{chapter}{4}
\renewcommand{\newscope}{IV-18}
\markboth{第四章第四分册}{平展态射补论与一种范畴等价}
\raggedbottom
\noindent{\small 第四章第四分册原印页码\quad """+r'\enspace '.join(
        r'\hyperlink{orig:IV4:'+str(n)+'}{'+str(n)+'}' for n in range(109,111))+r"""}\par
\hypertarget{orig:IV4:109}{}

""" + body
