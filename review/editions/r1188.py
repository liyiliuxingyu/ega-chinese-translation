"""提纲、权重图与卷首异扫。"""
from delta import apply
import re

def revise(book):
    return apply(book,'r1188')

def reader(book):
    a=book.index(r'% begin r681-84144')
    b=book.index(r'% end r685-84166',a)
    body=book[a:b].strip()
    c=book.index(r'\hypertarget{leaf:VL:P:2}{}\hypertarget{leaf:VL:F:151}')
    e=book.index(r'\hypertarget{leaf:VL:F:157}',c)
    body+='\n'+r'\par\clearpage\begingroup\def\newscope{V-L}\markboth{第五章　第三篇}{射影丛篇提要}'+'\n'
    body+=r'\source{法稿第 151、152 页，第 25 号稿第 138、139 面，合订英译第 86 页，单行英译第 2 页。第三篇提要}'+'\n'
    body+=book[c:e].strip()+'\n'+r'\par\endgroup'
    body=body.replace('% begin r685-84166', r'\par\clearpage'+'\n% begin r685-84166')
    body=body.replace('本节的目的之一是发展',r'\par\clearpage{}本节的目的之一是发展')
    assert body.count(r'\begingroup')==body.count(r'\endgroup')
    assert len(re.findall(r'\\ega[sp]\{',body))==0
    nums=set(re.findall(r'\\ega[sp]\{([\d.]+)\}',body))
    body=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
           lambda m:m[0]+r'\hypertarget{r1188:row:'+(m[1] or m[2])+'}{}',body)
    body=re.sub(r'\\hyperlink\{new:V-L-source:([\d.]+)\}',
           lambda m:r'\hyperlink{r1188:row:'+m[1]+'}' if m[1] in nums else m[0],body)
    return r"""\let\cleardoublepage\clearpage
\raggedbottom\setcounter{chapter}{5}
\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000
\renewcommand{\newscope}{V-L-source}
\markboth{第五章　来源补遗}{提纲、权重图与卷首异扫}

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
