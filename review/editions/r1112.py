"""图（D）与分歧。"""
from delta import apply
import re

def revise(book):
    return apply(book,'r1112')

def reader(book):
    a=book.index(r'% begin r582')
    b=book.index(r'% end r582',a)
    body=book[a:b].strip()
    assert body.count(r'\begingroup')==body.count(r'\endgroup')
    assert len(re.findall(r'\\ega[sp]\{',body))==1
    assert body.count(r'\begin{tikzcd}')==1 and body.count(r'\arrow[')==13
    nums=set(re.findall(r'\\ega[sp]\{([\d.]+)\}',body))
    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
           lambda m:m[0]+r'\hypertarget{r1112:row:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:V-S:([\d.]+)\}',
           lambda m:r'\hyperlink{r1112:row:'+m[1]+'}' if m[1] in nums else m[0],body)
    return r"""\let\cleardoublepage\clearpage
\raggedbottom\setcounter{chapter}{5}
\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000
\renewcommand{\newscope}{V-S}
\markboth{第五章　奇异零点与超奇异零点}{图（D）与分歧}
\source{法稿第 98 至 100 页，第 25 号稿第 144 至 146 面，合订英译第 63 至 65 页，单行英译第 3 至 5 页。图（D）与命题 7}
\begingroup
\def\Sym{\operatorname{Sym}}\def\gr{\operatorname{gr}}
\def\Oa{\OO}\def\Pp{\mathscr P}\def\Tt{\mathscr T}
""" + body + '\n' + r'\endgroup' + '\n'
