"""第五章射影丛篇　商层的截面与完全线性系"""
import re
from delta import apply


def revise(book):
    return apply(book, 'r794')


def reader(book):
    out=[r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\widowpenalty=10000\clubpenalty=10000
\setcounter{chapter}{5}
\renewcommand{\newscope}{V-L}
\markboth{第五章射影丛篇　商层的截面与完全线性系}{第五章射影丛篇　商层的截面与完全线性系}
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

\begingroup

\def\newscope{V-L}
\def\depth{\operatorname{depth}}
\def\Spec{\operatorname{Spec}}
\def\Ass{\operatorname{Ass}}
\def\OO{\mathcal O}
\def\FF{\mathcal F}
\def\JJ{\mathcal J}

"""]
    for a,b in [('% begin r637-83780', '% END continuations/v28_batch082.tex'), ('% begin r645-84238', '% end r645-84238'), ('% BEGIN continuations/v28_batch083.tex', '% end r649-83904')]:
        j=book.index(a)
        t=book[j:book.index(b,j+len(a))].strip()
        out.append(t)
    out.append(r"""\par\endgroup
\endgroup""")
    text='\n\n'.join(out)+'\n'
    targets=set(re.findall(r'\\ega[ps]\{([.\d]+)\}',text))
    targets -= set(re.findall(r'\\hypertarget\{new:V-L:([\d.]+)\}',text))
    if r'\def\newscope{V-L-depth}' in text:
        text=text.replace(r'\hyperlink{new:V-L-depth:3.2}',r'\hyperlink{r794:row:3.2}')
    text=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r794:row:'+(m[1] or m[2])+'}{}',text)
    return re.sub(r'\\hyperlink\{new:V-L:([\d.]+)\}',
                  lambda m:r'\hyperlink{r794:row:'+m[1]+'}' if m[1] in targets else m[0],text)
