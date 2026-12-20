"""第五章光滑型与初等奇点　改题、勘误和两行退文"""
import re
from delta import apply


def revise(book):
    return apply(book, 'r762')


def reader(book):
    out=[r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\widowpenalty=10000\clubpenalty=10000
\setcounter{chapter}{5}
\renewcommand{\newscope}{V-S}
\markboth{第五章光滑型与初等奇点　改题、勘误和两行退文}{第五章光滑型与初等奇点　改题、勘误和两行退文}
\begingroup
\def\m{\mathfrak m}\def\Sym{\operatorname{Sym}}\def\gr{\operatorname{gr}}\def\Pp{\mathscr P}
"""]
    for a,b in [('% begin r598', '% end r598'), ('\\egap{15.2}', '\\medskip\n\\noindent\\textbf{译者补证'), ('\\egap{15.3}', '\\medskip\n\\noindent\\textbf{译者补证'), ('\\egap{15.6}', '\\medskip\n\\noindent\\textbf{译者补证'), ('\\egap{15.7}', '\\medskip\n\\hypertarget{v-s:15.7:geometric}')]:
        j=book.index(a)
        t=book[j:book.index(b,j+len(a))].strip()
        out.append(t)
    out.append(r"""
\endgroup""")
    text='\n\n'.join(out)+'\n'
    targets=set(re.findall(r'\\ega[ps]\{([.\d]+)\}',text))
    text=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]+\}|p\{([\d.]+)\})',
                lambda m:m[0]+r'\hypertarget{r762:row:'+(m[1] or m[2])+'}{}',text)
    return re.sub(r'\\hyperlink\{new:V-S:([\d.]+)\}',
                  lambda m:r'\hyperlink{r762:row:'+m[1]+'}' if m[1] in targets else m[0],text)
