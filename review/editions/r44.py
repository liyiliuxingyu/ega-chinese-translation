"""Chapter 0, 3.1–3.4 with all four author corrections and both related indices."""
import re

from delta import apply


def revise(book):
    return apply(book, 'r44')


def reader(book):
    def part(a,b,offset=0):
        i=book.index(a,offset)
        return book[i:book.index(b,i)].strip()+'\n'

    body=r"""\setcounter{chapter}{0}
\setcounter{section}{2}
\renewcommand{\B}{\mathfrak B}
\raggedbottom
\interfootnotelinepenalty=10000
\markboth{第 0 章\quad 预备知识}{层的补充知识}
\hypertarget{orig:I:23}{}%
""" + part('% BEGIN chapters/ch0_s3.tex',r'\subsection{预层的逆像}').rstrip().removesuffix(
        r'\Needspace{10\baselineskip}').strip() + r"""

\Needspace{12\baselineskip}
\section*{勘误与增补（节选）}
\src{清单一，第二卷，217}
\begin{description}[style=standard,leftmargin=2em]
""" + part(r'\item[（0，3.1.6）]',r'\item[（0，4.1.1）]') + r"""
\end{description}
\src{清单二 A，第三卷第二分册，累计页码 217}
""" + part(r'\newcommand{\typo}[2]',r'\typo{$0_{\mathrm I}$，4.2.1}')
    for title,k in [('记号',5),('术语',11)]:
        table=part(r'\begingroup\small',r'\end{longtable}',book.index(r'\chapter*{第一卷原著'+title+'索引}'))
        head,rows=table.split(r'\bottomrule\endfoot')
        selected=[]
        count=0
        for line in rows.splitlines():
            if line.startswith(r'\multicolumn'):
                caption=line
            if re.search(r'para:0:3\.[1-4]\.', line):
                if caption not in selected:
                    selected.append(caption)
                selected.append(line)
                count+=1
        assert count==k,(title,count)
        body+='\n'+r'\Needspace{11\baselineskip}\section*{第一卷原著'+title+'索引（节选）}\n'
        body+=head+r'\bottomrule\endfoot'+'\n'+'\n'.join(selected)+r"""
\end{longtable}
\endgroup
"""
    body=re.sub(r'\\egapar\{([0-9.]+)\}',r'\g<0>\\hypertarget{r44:0:\1}{}',body)
    return body.replace(r'\hyperlink{para:0:',r'\hyperlink{r44:0:')
