"""第五章二次型附录　齐性空间态射的边批与卷末校字"""
import re
from delta import apply


def revise(book):
    return apply(book, 'r754')


def reader(book):
    out=[r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\widowpenalty=10000\clubpenalty=10000
\setcounter{chapter}{5}
\renewcommand{\newscope}{V-Q}
\markboth{第五章二次型附录　齐性空间态射的边批与卷末校字}{第五章二次型附录　齐性空间态射的边批与卷末校字}
\begingroup
\def\Qsp{\mathscr Q}\def\Sym{\operatorname{Sym}}\def\Isom{\operatorname{Isom}}\def\Spec{\operatorname{Spec}}
"""]
    for a,b in [('% begin r618', '再补引理 \\hyperlink{new:V-Q:16.11.1}'), ('\\noindent\\textbf{作者按语。}\n本来可以一开头就把', '\\medskip\n\\noindent\\textbf{译者补证。}'), ('% begin r626', '\\medskip\n\\noindent\\textbf{译者补证。}')]:
        j=book.index(a)
        t=book[j:book.index(b,j+len(a))].strip()
        out.append(t)
    out.append(r"""
\endgroup""")
    text='\n\n'.join(out)+'\n'
    targets=set(re.findall(r'\\ega[ps]\{([.\d]+)\}',text))
    text=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r754:row:'+(m[1] or m[2])+'}{}',text)
    return re.sub(r'\\hyperlink\{new:V-Q:([\d.]+)\}',
                  lambda m:r'\hyperlink{r754:row:'+m[1]+'}' if m[1] in targets else m[0],text)
