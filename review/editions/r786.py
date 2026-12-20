"""第五章射影丛篇　固定点、转置与无固定分支的线性系"""
import re
from delta import apply


def revise(book):
    return apply(book, 'r786')


def reader(book):
    out=[r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\widowpenalty=10000\clubpenalty=10000
\setcounter{chapter}{5}
\renewcommand{\newscope}{V-L}
\markboth{第五章射影丛篇　固定点、转置与无固定分支的线性系}{第五章射影丛篇　固定点、转置与无固定分支的线性系}
\begingroup

\def\newscope{V-D}
\def\OO{\mathcal O}
\def\LL{\mathcal L}
\def\NN{\mathcal N}
\def\PP{\mathbf P}
\def\Div{\operatorname{Div}}
\def\Sym{\operatorname{Sym}}
\def\pr{\operatorname{pr}}
\def\unread{\ensuremath{[\![}\mbox{未辨}\ensuremath{]\!]}}


"""]
    for a,b in [('% BEGIN continuations/v28_batch077.tex', '% END continuations/v28_batch079.tex'), ('% begin r613-84194', '% end r613-84194')]:
        j=book.index(a)
        t=book[j:book.index(b,j+len(a))].strip()
        out.append(t)
    out.append(r"""
\endgroup""")
    text='\n\n'.join(out)+'\n'
    targets=set(re.findall(r'\\ega[ps]\{([.\d]+)\}',text))
    targets -= set(re.findall(r'\\hypertarget\{new:V-L:([\d.]+)\}',text))
    if r'\def\newscope{V-L-depth}' in text:
        text=text.replace(r'\hyperlink{new:V-L-depth:3.2}',r'\hyperlink{r786:row:3.2}')
    text=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r786:row:'+(m[1] or m[2])+'}{}',text)
    return re.sub(r'\\hyperlink\{new:V-L:([\d.]+)\}',
                  lambda m:r'\hyperlink{r786:row:'+m[1]+'}' if m[1] in targets else m[0],text)
