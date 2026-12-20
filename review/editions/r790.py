"""第五章射影丛篇　伪态射的非退化条件与除子延拓"""
import re
from delta import apply


def revise(book):
    return apply(book, 'r790')


def reader(book):
    out=[r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\widowpenalty=10000\clubpenalty=10000
\setcounter{chapter}{5}
\renewcommand{\newscope}{V-L}
\markboth{第五章射影丛篇　伪态射的非退化条件与除子延拓}{第五章射影丛篇　伪态射的非退化条件与除子延拓}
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
    for a,b in [('% BEGIN continuations/v28_batch080.tex', '% end r633-83768'), ('% begin r633-84216', '% end r633-84216')]:
        j=book.index(a)
        t=book[j:book.index(b,j+len(a))].strip()
        out.append(t)
    out.append(r"""\par\endgroup
\endgroup""")
    text='\n\n'.join(out)+'\n'
    targets=set(re.findall(r'\\ega[ps]\{([.\d]+)\}',text))
    targets -= set(re.findall(r'\\hypertarget\{new:V-L:([\d.]+)\}',text))
    if r'\def\newscope{V-L-depth}' in text:
        text=text.replace(r'\hyperlink{new:V-L-depth:3.2}',r'\hyperlink{r790:row:3.2}')
    text=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r790:row:'+(m[1] or m[2])+'}{}',text)
    return re.sub(r'\\hyperlink\{new:V-L:([\d.]+)\}',
                  lambda m:r'\hyperlink{r790:row:'+m[1]+'}' if m[1] in targets else m[0],text)
