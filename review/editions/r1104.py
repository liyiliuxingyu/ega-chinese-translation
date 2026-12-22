"""奇异零点与重数。"""
from delta import apply
import re

def revise(book):
    return apply(book,'r1104')

def reader(book):
    a=book.index(r'\hypertarget{leaf:VS:P:1}{}')
    b=book.index(r'% EAR-P10',a)
    body=book[a:b].strip()
    assert body.count(r'\begingroup')==body.count(r'\endgroup')
    assert len(re.findall(r'\\ega[sp]\{',body))==4
    nums=set(re.findall(r'\\ega[sp]\{([\d.]+)\}',body))
    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
           lambda m:m[0]+r'\hypertarget{r1104:row:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:V-S:([\d.]+)\}',
           lambda m:r'\hyperlink{r1104:row:'+m[1]+'}' if m[1] in nums else m[0],body)
    return r"""\let\cleardoublepage\clearpage
\raggedbottom\setcounter{chapter}{5}
\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000
\renewcommand{\newscope}{V-S}
\markboth{第五章　奇异零点与超奇异零点}{奇异零点与重数}
\source{法稿第 95、96 页，第 25 号稿第 141、142 面，合订英译第 62 页，单行英译第 1、2 页。篇题至附注 4}
\begingroup
\def\Sym{\operatorname{Sym}}\def\gr{\operatorname{gr}}
\def\Oa{\OO}\def\Pp{\mathscr P}\def\Tt{\mathscr T}
""" + body + '\n' + r'\endgroup' + '\n'
