"""第五章奇异零点篇　增广与初等奇点的几个判据"""
import re
from delta import apply


def revise(book):
    return apply(book, 'r806')


def reader(book):
    out=[r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\widowpenalty=10000\clubpenalty=10000
\setcounter{chapter}{5}
\renewcommand{\newscope}{V-S}
\markboth{第五章奇异零点篇　增广与初等奇点的几个判据}{第五章奇异零点篇　增广与初等奇点的几个判据}
\begingroup

"""]
    for a,b in [('% begin r590', '% end r594'), ('% BEGIN continuations/v25_section17_65.tex', '% END continuations/v25_section17_65.tex'), ('% begin r606', '% end r606')]:
        j=book.index(a)
        t=book[j:book.index(b,j+len(a))].strip()
        out.append(t)
    out.append(r"""
\endgroup""")
    text='\n\n'.join(out)+'\n'
    targets=set(re.findall(r'\\ega[ps]\{([.\d]+)\}',text))
    targets -= set(re.findall(r'\\hypertarget\{new:V-S:([\d.]+)\}',text))
    if r'\def\newscope{V-L-depth}' in text:
        text=text.replace(r'\hyperlink{new:V-L-depth:3.2}',r'\hyperlink{r806:row:3.2}')
    text=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r806:row:'+(m[1] or m[2])+'}{}',text)
    return re.sub(r'\\hyperlink\{new:V-S:([\d.]+)\}',
                  lambda m:r'\hyperlink{r806:row:'+m[1]+'}' if m[1] in targets else m[0],text)
