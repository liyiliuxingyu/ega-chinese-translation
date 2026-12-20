"""第五章二次型附录　奇秩标准型与修正判别式"""
import re
from delta import apply


def revise(book):
    return apply(book, 'r758')


def reader(book):
    out=[r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\widowpenalty=10000\clubpenalty=10000
\setcounter{chapter}{5}
\renewcommand{\newscope}{V-Q}
\markboth{第五章二次型附录　奇秩标准型与修正判别式}{第五章二次型附录　奇秩标准型与修正判别式}
\begingroup

"""]
    for a,b in [('% begin r610', '% end r614')]:
        j=book.index(a)
        t=book[j:book.index(b,j+len(a))].strip()
        out.append(t)
    out.append(r"""\endgroup
\endgroup""")
    text='\n\n'.join(out)+'\n'
    targets=set(re.findall(r'\\ega[ps]\{([.\d]+)\}',text))
    text=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r758:row:'+(m[1] or m[2])+'}{}',text)
    return re.sub(r'\\hyperlink\{new:V-Q:([\d.]+)\}',
                  lambda m:r'\hyperlink{r758:row:'+m[1]+'}' if m[1] in targets else m[0],text)
