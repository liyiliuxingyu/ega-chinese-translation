"""第五章线性系篇　伪态射、参数与除子集合"""
import re
from delta import apply


def revise(book):
    return apply(book, 'r818')


def reader(book):
    out=[r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\widowpenalty=10000\clubpenalty=10000
\setcounter{chapter}{5}
\renewcommand{\newscope}{V-L}
\markboth{第五章线性系篇　伪态射、参数与除子集合}{第五章线性系篇　伪态射、参数与除子集合}
\begingroup

"""]
    for a,b in [('% BEGIN continuations/v28_batch079.tex', '% END continuations/v28_batch085.tex')]:
        j=book.index(a)
        t=book[j:book.index(b,j+len(a))].strip()
        out.append(t)
    out.append(r"""
\endgroup""")
    text='\n\n'.join(out)+'\n'
    targets=set(re.findall(r'\\ega[ps]\{([.\d]+)\}',text))
    targets -= set(re.findall(r'\\hypertarget\{new:V-L:([\d.]+)\}',text))
    if r'\def\newscope{V-L-depth}' in text:
        text=text.replace(r'\hyperlink{new:V-L-depth:3.2}',r'\hyperlink{r818:row:3.2}')
    text=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r818:row:'+(m[1] or m[2])+'}{}',text)
    return re.sub(r'\\hyperlink\{new:V-L:([\d.]+)\}',
                  lambda m:r'\hyperlink{r818:row:'+m[1]+'}' if m[1] in targets else m[0],text)
