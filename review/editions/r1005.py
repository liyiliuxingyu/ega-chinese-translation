"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1005')


def reader(book):
    a=book.index(r'\src{\hyperlink{orig:IV.1:144}{144}')
    b=book.index(r'% END continuations/iv0_20_6b.tex',a)
    t=book[a:b].strip()

    t=t.replace('有两条分裂正合列',r'\enlargethispage{1.2\baselineskip}\setlength{\abovedisplayskip}{5pt}\setlength{\belowdisplayskip}{5pt}有两条分裂正合列',1)
    t=re.sub(r'\\ega(?:s\{([\d.]+)\}\{[^{}]*\}|p\{([\d.]+)\})',lambda m:m[0]+r'\hypertarget{r1005:0:'+(m[1] or m[2])+'}{}',t)
    return r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}\setcounter{section}{20}\setcounter{subsection}{6}
\interfootnotelinepenalty=10000
\markboth{第 0 章（续）　预备知识}{非完美性模的换底与商环的特征同态}

""" + t.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r1005:0:')+'\n'
