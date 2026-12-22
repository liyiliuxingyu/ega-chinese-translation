"""多重射影丛的部分次数。"""
from delta import apply
import re

def revise(book):
    return apply(book,'r1136')

def reader(book):
    a=book.index(r'\hypertarget{leaf:VL:P:9}')
    b=book.index(r'\par\endgroup',a)
    body=book[a:b].strip()
    assert body.count(r'\begingroup')==body.count(r'\endgroup')
    assert len(re.findall(r'\\ega[sp]\{',body))==6
    nums=set(re.findall(r'\\ega[sp]\{([\d.]+)\}',body))
    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
           lambda m:m[0]+r'\hypertarget{r1136:row:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:V-L:([\d.]+)\}',
           lambda m:r'\hyperlink{r1136:row:'+m[1]+'}' if m[1] in nums else m[0],body)
    return r"""\let\cleardoublepage\clearpage
\raggedbottom\setcounter{chapter}{5}
\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000
\renewcommand{\newscope}{V-L}
\markboth{第五章　射影丛与线性系}{多重射影丛的部分次数}
\source{法稿第 121 至 123 页，第 25 号稿第 108 至 110 面，合订英译第 94、95 页，单行英译第 9 页。第 2.5 段至推论 2.10}
\begingroup
\def\MM{\mathscr M}\def\EE{\mathscr E}\def\Pic{\operatorname{Pic}}\def\Sym{\operatorname{Sym}}
\def\Proj{\operatorname{Proj}}\def\Spec{\operatorname{Spec}}\def\Hom{\operatorname{Hom}}
\def\Aut{\operatorname{Aut}}\def\End{\operatorname{End}}\def\Div{\operatorname{Div}}
\def\nn{\boldsymbol n}
""" + body + '\n' + r'\endgroup' + '\n'
