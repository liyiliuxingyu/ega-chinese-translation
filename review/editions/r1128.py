"""射影丛的同构与射影群。"""
from delta import apply
import re

def revise(book):
    return apply(book,'r1128')

def reader(book):
    a=book.index(r'\egas{1.6}{定理}')
    b=book.index(r'% end r638',a)
    body=book[a:b].strip()
    assert body.count(r'\begingroup')==body.count(r'\endgroup')
    assert len(re.findall(r'\\ega[sp]\{',body))==4
    nums=set(re.findall(r'\\ega[sp]\{([\d.]+)\}',body))
    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
           lambda m:m[0]+r'\hypertarget{r1128:row:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:V-L:([\d.]+)\}',
           lambda m:r'\hyperlink{r1128:row:'+m[1]+'}' if m[1] in nums else m[0],body)
    return r"""\let\cleardoublepage\clearpage
\raggedbottom\setcounter{chapter}{5}
\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000
\renewcommand{\newscope}{V-L}
\markboth{第五章　射影丛与线性系}{射影丛的同构与射影群}
\source{法稿第 118、119 页，第 25 号稿第 105、106 面，合订英译第 91、92 页，单行英译第 6、7 页。定理 1.6 至评注 1.9、作者旁批}
\begingroup
\def\MM{\mathscr M}\def\EE{\mathscr E}\def\Pic{\operatorname{Pic}}\def\Sym{\operatorname{Sym}}
\def\Proj{\operatorname{Proj}}\def\Spec{\operatorname{Spec}}\def\Hom{\operatorname{Hom}}
\def\Aut{\operatorname{Aut}}\def\End{\operatorname{End}}\def\Div{\operatorname{Div}}
""" + body + '\n' + r'\endgroup' + '\n'
