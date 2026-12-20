"""第五章射影丛篇　射影标架与无穷小判据"""
import re
from delta import apply


def revise(book):
    return apply(book, 'r798')


def reader(book):
    out=[r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\widowpenalty=10000\clubpenalty=10000
\setcounter{chapter}{5}
\renewcommand{\newscope}{V-L}
\markboth{第五章射影丛篇　射影标架与无穷小判据}{第五章射影丛篇　射影标架与无穷小判据}
\begingroup

% 第28版实页对读：法稿物理140–143；英稿物理106–108；只到域底证明末。原独立译稿另存。
\begingroup
\def\newscope{V-L}
\def\Spec{\operatorname{Spec}}
\def\Aut{\operatorname{Aut}}
\def\Div{\operatorname{Div}}
\def\OO{\mathcal O}
\def\PP{\mathbf P}

"""]
    for a,b in [('% begin r653-83939', '% END continuations/v28_batch085.tex'), ('\\subsec{正向条目}', '% end r681-84144')]:
        j=book.index(a)
        t=book[j:book.index(b,j+len(a))].strip()
        out.append(t)
    out.append(r"""
\endgroup""")
    text='\n\n'.join(out)+'\n'
    targets=set(re.findall(r'\\ega[ps]\{([.\d]+)\}',text))
    targets -= set(re.findall(r'\\hypertarget\{new:V-L:([\d.]+)\}',text))
    if r'\def\newscope{V-L-depth}' in text:
        text=text.replace(r'\hyperlink{new:V-L-depth:3.2}',r'\hyperlink{r798:row:3.2}')
    text=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r798:row:'+(m[1] or m[2])+'}{}',text)
    return re.sub(r'\\hyperlink\{new:V-L:([\d.]+)\}',
                  lambda m:r'\hyperlink{r798:row:'+m[1]+'}' if m[1] in targets else m[0],text)
