"""EGA IV.1, original pagination and mathematical collation."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r833')


def reader(book):
    a=book.index(r'\hypertarget{leaf:IV.1:1}{}')
    b=book.index('% END backmatter/v28_iv1_front.tex',a)
    f=book[a:b]
    c=book.index(r'\hypertarget{orig:IV.1:5}{}')
    d=book.index(r'\egas{14.1.11}',c)
    t=book[c:d]
    t=re.sub(r'\\ega[ps]\{([\d.]+)\}(?:\{[^{}]*\})?',lambda m:m[0]+r'\hypertarget{r833:0:'+m[1]+'}{}',t)
    t=t.replace(r'\hyperlink{new:0-IV:',r'\hyperlink{r833:0:')
    out=[r"""\raggedbottom\let\cleardoublepage\clearpage
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}
\markboth{第 0 章（续）　预备知识}{拓扑空间的组合维数}
\interfootnotelinepenalty=10000
""",f,r'\clearpage',t,r'\par\bigskip\noindent\textbf{译者附录　提要所引书目（摘自第一卷和本分册）}\par\smallskip']
    for k in (1,12,13,17):
        start=book.index(r'\bibitem['+str(k)+']{b'+str(k)+'}')
        row=book[book.index('}',start)+1:book.index(r'\bibitem[',start+1)].strip()
        row='\n'.join(s for s in row.splitlines() if not s.startswith('%'))
        out.append(r'\par\noindent\hypertarget{cite.b'+str(k)+'}{}['+str(k)+r']\quad '+row+r'\par\smallskip')
    p=book.index(r'\hypertarget{bib:IV.1:30}{}')
    out.append(r'\par\noindent[30]\quad '+book[p:book.index('\n',p)])
    return '\n'.join(out)+'\n'
