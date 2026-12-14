"""EGA I, chapter 0, section 2, original index entries and list I."""
import re
from delta import apply

def revise(book):
    return apply(book,'r42')

def reader(book):
    def part(a,b,offset=0):
        i=book.index(a,offset)
        return book[i:book.index(b,i)].strip()+'\n'
    src=r"""\setcounter{chapter}{0}
\setcounter{section}{1}
\markboth{第 0 章\quad 预备知识}{不可约空间与诺特空间}
\interfootnotelinepenalty=10000
"""+part('% BEGIN chapters/ch0_s2.tex','% END chapters/ch0_s2.tex')
    src+=r"""
\Needspace{12\baselineskip}
\section*{勘误与增补（清单一，节选）}
\src{第二卷，217}
\begin{description}[style=standard,leftmargin=2em]
"""+part(r'\item[（0，2.1.3）]',r'\item[（0，3.1.6）]')+r"""
\end{description}
"""
    idx=book.index(r'\chapter*{第一卷原著术语索引}')
    src+=r"""
\Needspace{17\baselineskip}
\section*{第一卷术语索引（节选）}
"""+part(r'\begingroup\small','% EGAI.pdf 218 / 原印 219',idx)
    entries=part('% EGAI.pdf 218 / 原印 219','% EGAI.pdf 223 / 原印 224',idx)
    selected=[]
    for line in entries.splitlines():
        if line.startswith(r'\multicolumn'):
            title=line
        if r'para:0:2.' in line:
            if title not in selected:
                selected.append(title)
            selected.append(line)
    assert len(selected)==14
    src+='\n'.join(selected)+r"""
\end{longtable}
\endgroup
"""
    # Explicit local destinations so that the standalone link filter sees chapter 0.
    src=re.sub(r'\\egapar\{([0-9.]+)\}',lambda m:m[0]+r'\hypertarget{r42:0:'+m[1]+'}{}',src)
    return src.replace(r'\hyperlink{para:0:',r'\hyperlink{r42:0:')
