"""无穷小偏差与单态射。"""
from delta import apply
import re

def revise(book):
    return apply(book,'r1176')

def reader(book):
    a=book.index(r'% begin r657-83967')
    b=book.index(r'% end r661-83995',a)
    body=book[a:b].strip()
    assert body.count(r'\begingroup')==body.count(r'\endgroup')
    assert len(re.findall(r'\\ega[sp]\{',body))==0
    nums=set(re.findall(r'\\ega[sp]\{([\d.]+)\}',body))
    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
           lambda m:m[0]+r'\hypertarget{r1176:row:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:V-L:([\d.]+)\}',
           lambda m:r'\hyperlink{r1176:row:'+m[1]+'}' if m[1] in nums else m[0],body)
    return r"""\let\cleardoublepage\clearpage
\raggedbottom\setcounter{chapter}{5}
\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000
\renewcommand{\newscope}{V-L}
\markboth{第五章　除子的线性系}{无穷小偏差与单态射}
\source{法稿第 143 至 145 页，第 25 号稿第 130 至 132 面，合订英译第 108 至 110 页，单行英译第 21 至 23 页。命题 4.3 的一般情形与作者的写作说明}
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
