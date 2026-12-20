"""第五章二次型篇　修正判别式与非约化底"""
import re
from delta import apply


def revise(book):
    return apply(book, 'r810')


def reader(book):
    out=[r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\widowpenalty=10000\clubpenalty=10000
\setcounter{chapter}{5}
\renewcommand{\newscope}{V-Q}
\markboth{第五章二次型篇　修正判别式与非约化底}{第五章二次型篇　修正判别式与非约化底}
\begingroup

"""]
    for a,b in [('% begin r610', '% end r626')]:
        j=book.index(a)
        t=book[j:book.index(b,j+len(a))].strip()
        out.append(t)
    out.append(r"""
\endgroup""")
    text='\n\n'.join(out)+'\n'
    targets=set(re.findall(r'\\ega[ps]\{([.\d]+)\}',text))
    targets -= set(re.findall(r'\\hypertarget\{new:V-Q:([\d.]+)\}',text))
    if r'\def\newscope{V-L-depth}' in text:
        text=text.replace(r'\hyperlink{new:V-L-depth:3.2}',r'\hyperlink{r810:row:3.2}')
    text=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r810:row:'+(m[1] or m[2])+'}{}',text)
    return re.sub(r'\\hyperlink\{new:V-Q:([\d.]+)\}',
                  lambda m:r'\hyperlink{r810:row:'+m[1]+'}' if m[1] in targets else m[0],text)
