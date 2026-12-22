"""正交群的光滑性与局部等平凡性。"""
from delta import apply
import re

def revise(book):
    return apply(book,'r1100')

def reader(book):
    a=book.index(r'\egap{16.13}')
    b=book.index(r'\endgroup',a)
    body=book[a:b].strip()
    assert body.count(r'\begingroup')==body.count(r'\endgroup')
    assert len(re.findall(r'\\ega[sp]\{',body))==2
    nums=set(re.findall(r'\\ega[sp]\{([\d.]+)\}',body))
    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
           lambda m:m[0]+r'\hypertarget{r1100:row:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:V-Q:([\d.]+)\}',
           lambda m:r'\hyperlink{r1100:row:'+m[1]+'}' if m[1] in nums else m[0],body)
    return r"""\let\cleardoublepage\clearpage
\raggedbottom\setcounter{chapter}{5}
\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000
\renewcommand{\newscope}{V-Q}
\markboth{第五章　光滑二次型}{正交群的光滑性与局部等平凡性}
\source{法稿第 170、171 页，第 25 号稿第 184、185 面，合订英译第 84、85 页。16.13 至原稿末}
\begingroup
\def\Qsp{\mathscr Q}\def\Sym{\operatorname{Sym}}\def\Isom{\operatorname{Isom}}
\def\Spec{\operatorname{Spec}}
""" + body + '\n' + r'\endgroup' + '\n'
