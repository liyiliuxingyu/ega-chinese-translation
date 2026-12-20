"""第五章射影丛篇　多次数和有效相对除子的可表性"""
import re
from delta import apply


def revise(book):
    return apply(book, 'r782')


def reader(book):
    out=[r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\widowpenalty=10000\clubpenalty=10000
\setcounter{chapter}{5}
\renewcommand{\newscope}{V-L}
\markboth{第五章射影丛篇　多次数和有效相对除子的可表性}{第五章射影丛篇　多次数和有效相对除子的可表性}
\begingroup

\begingroup

\def\newscope{V-L}
\def\MM{\mathscr M}
\def\EE{\mathscr E}
\def\Pic{\operatorname{Pic}}
\def\Sym{\operatorname{Sym}}
\def\Proj{\operatorname{Proj}}
\def\Spec{\operatorname{Spec}}
\def\Hom{\operatorname{Hom}}
\def\Aut{\operatorname{Aut}}
\def\End{\operatorname{End}}
\def\Div{\operatorname{Div}}
"""]
    for a,b in [('% begin r642', '% end r650')]:
        j=book.index(a)
        t=book[j:book.index(b,j+len(a))].strip()
        out.append(t)
    out.append(r"""
\endgroup""")
    text='\n\n'.join(out)+'\n'
    targets=set(re.findall(r'\\ega[ps]\{([.\d]+)\}',text))
    text=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r782:row:'+(m[1] or m[2])+'}{}',text)
    return re.sub(r'\\hyperlink\{new:V-L:([\d.]+)\}',
                  lambda m:r'\hyperlink{r782:row:'+m[1]+'}' if m[1] in targets else m[0],text)
