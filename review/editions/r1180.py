"""下降与除子集合。"""
from delta import apply
import re

def revise(book):
    return apply(book,'r1180')

def reader(book):
    a=book.index(r'% begin r665-84022')
    b=book.index(r'% end r673-84083',a)
    body=book[a:b].strip()
    assert body.count(r'\begingroup')==body.count(r'\endgroup')
    assert len(re.findall(r'\\ega[sp]\{',body))==1
    nums=set(re.findall(r'\\ega[sp]\{([\d.]+)\}',body))
    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
           lambda m:m[0]+r'\hypertarget{r1180:row:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:V-L:([\d.]+)\}',
           lambda m:r'\hyperlink{r1180:row:'+m[1]+'}' if m[1] in nums else m[0],body)
    return r"""\let\cleardoublepage\clearpage
\raggedbottom\setcounter{chapter}{5}
\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000
\renewcommand{\newscope}{V-L}
\markboth{第五章　除子的线性系}{下降与除子集合}
\source{法稿第 145 至 147 页，第 25 号稿第 132 至 134 面，合订英译第 110、111 页，单行英译第 23、24 页。由命题 4.3 的意义至 4.4 与末句}
\begingroup
\def\MM{\mathscr M}\def\EE{\mathscr E}\def\Pic{\operatorname{Pic}}\def\Sym{\operatorname{Sym}}
\def\Proj{\operatorname{Proj}}\def\Spec{\operatorname{Spec}}\def\Hom{\operatorname{Hom}}
\def\Aut{\operatorname{Aut}}\def\End{\operatorname{End}}\def\Div{\operatorname{Div}}
\def\OO{\mathcal O}\def\LL{\mathcal L}\def\NN{\mathcal N}
\def\pr{\operatorname{pr}}\def\Supp{\operatorname{Supp}}
\def\Ass{\operatorname{Ass}}\def\Spec{\operatorname{Spec}}
\def\PP{\mathbf P}\def\Ens{\operatorname{Ens}}\def\FF{\mathcal F}
\def\JJ{\mathcal J}\def\depth{\operatorname{depth}}
\def\Grass{\operatorname{Grass}}\def\HH{\mathcal{H}\!om}
\def\m{\mathfrak m}\def\unread{\ensuremath{[\![}\mbox{未辨}\ensuremath{]\!]}}
""" + body + '\n' + r'\endgroup' + '\n'
