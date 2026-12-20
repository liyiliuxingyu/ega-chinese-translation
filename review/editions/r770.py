"""第五章奇异零点篇　增广、秩条件与补稿勘误"""
import re
from delta import apply


def revise(book):
    return apply(book, 'r770')


def reader(book):
    out=[r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\widowpenalty=10000\clubpenalty=10000
\setcounter{chapter}{5}
\renewcommand{\newscope}{V-S}
\markboth{第五章奇异零点篇　增广、秩条件与补稿勘误}{第五章奇异零点篇　增广、秩条件与补稿勘误}
\begingroup

"""]
    for a,b in [('% begin r590', '% end r594')]:
        j=book.index(a)
        t=book[j:book.index(b,j+len(a))].strip()
        out.append(t)
    out.append(r"""
\endgroup""")
    text='\n\n'.join(out)+'\n'
    targets=set(re.findall(r'\\ega[ps]\{([.\d]+)\}',text))
    text=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r770:row:'+(m[1] or m[2])+'}{}',text)
    return re.sub(r'\\hyperlink\{new:V-S:([\d.]+)\}',
                  lambda m:r'\hyperlink{r770:row:'+m[1]+'}' if m[1] in targets else m[0],text)
