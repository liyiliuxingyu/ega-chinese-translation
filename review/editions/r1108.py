"""二阶主部与极化行列式。"""
from delta import apply
import re

def revise(book):
    return apply(book,'r1108')

def reader(book):
    a=book.index(r'% EAR-P10')
    b=book.index(r'% end r578',a)
    body=book[a:b].strip()
    assert body.count(r'\begingroup')==body.count(r'\endgroup')
    assert len(re.findall(r'\\ega[sp]\{',body))==1
    nums=set(re.findall(r'\\ega[sp]\{([\d.]+)\}',body))
    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
           lambda m:m[0]+r'\hypertarget{r1108:row:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:V-S:([\d.]+)\}',
           lambda m:r'\hyperlink{r1108:row:'+m[1]+'}' if m[1] in nums else m[0],body)
    return r"""\let\cleardoublepage\clearpage
\raggedbottom\setcounter{chapter}{5}
\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000
\renewcommand{\newscope}{V-S}
\markboth{第五章　奇异零点与超奇异零点}{二阶主部与极化行列式}
\source{法稿第 96 至 98 页，第 25 号稿第 142 至 144 面，合订英译第 62、63 页，单行英译第 2、3 页。附注 4 后至命题 6 的拟写提示}
\begingroup
\def\Sym{\operatorname{Sym}}\def\gr{\operatorname{gr}}
\def\Oa{\OO}\def\Pp{\mathscr P}\def\Tt{\mathscr T}
""" + body + '\n' + r'\endgroup' + '\n'
