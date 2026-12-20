"""第五章奇异零点篇　两种英本及判别式的扭曲"""
import re
from delta import apply


def revise(book):
    return apply(book, 'r802')


def reader(book):
    out=[r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\widowpenalty=10000\clubpenalty=10000
\setcounter{chapter}{5}
\renewcommand{\newscope}{V-S}
\markboth{第五章奇异零点篇　两种英本及判别式的扭曲}{第五章奇异零点篇　两种英本及判别式的扭曲}
\begingroup

"""]
    for a,b in [('% begin r578', '% end r586')]:
        j=book.index(a)
        t=book[j:book.index(b,j+len(a))].strip()
        out.append(t)
    out.append(r"""
\endgroup""")
    text='\n\n'.join(out)+'\n'
    targets=set(re.findall(r'\\ega[ps]\{([.\d]+)\}',text))
    targets -= set(re.findall(r'\\hypertarget\{new:V-S:([\d.]+)\}',text))
    if r'\def\newscope{V-L-depth}' in text:
        text=text.replace(r'\hyperlink{new:V-L-depth:3.2}',r'\hyperlink{r802:row:3.2}')
    text=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r802:row:'+(m[1] or m[2])+'}{}',text)
    return re.sub(r'\\hyperlink\{new:V-S:([\d.]+)\}',
                  lambda m:r'\hyperlink{r802:row:'+m[1]+'}' if m[1] in targets else m[0],text)
