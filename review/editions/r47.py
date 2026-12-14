"""Chapter 0 §4. The corrections on the dual apply to the terminology index only."""
import re

from delta import apply


def revise(book):
    return apply(book, 'r47')


def reader(book):
    def part(a,b,offset=0):
        i=book.index(a,offset)
        return book[i:book.index(b,i)].strip()+'\n'

    body=r"""\setcounter{chapter}{0}
\setcounter{section}{3}
\renewcommand{\B}{\mathfrak B}
\raggedbottom
\interfootnotelinepenalty=10000
\markboth{第 0 章\quad 预备知识}{赋环空间}
\hypertarget{orig:I:35}{}%
""" + part('% BEGIN chapters/ch0_s4.tex','% END chapters/ch0_s4.tex') + r"""
\Needspace{12\baselineskip}
\section*{勘误与增补（节选）}
\src{清单一，第二卷，217}
\begin{description}[style=standard,leftmargin=2em]
""" + part(r'\item[（0，4.1.1）]',r'\item[（0，5.1.2）]') + r"""
\end{description}
\src{清单二 A，第三卷第二分册，累计页码 217—218}
""" + next(row for row in book.splitlines() if row.startswith(r'\newcommand{\typo}[2]'))+'\n'
    body+=part(r'\typo{$0_{\mathrm I}$，4.2.1}',r'\typo{$0_{\mathrm I}$，5.1.3}')
    body+=part(r'\typo{第一卷术语索引}',r'\typo{II，1.5.2}')
    for title,k in [('记号',11),('术语',29)]:
        table=part(r'\begingroup\small',r'\end{longtable}',book.index(r'\chapter*{第一卷原著'+title+'索引}'))
        head,rows=table.split(r'\bottomrule\endfoot')
        selected=[]
        count=0
        for line in rows.splitlines():
            if line.startswith(r'\multicolumn'):
                caption=line
            if re.search(r'para:0:4\.[1-4]\.', line):
                if caption not in selected:
                    if '221' in caption:
                        selected.append(r'\pagebreak')
                    selected.append(caption)
                selected.append(line)
                count+=1
        assert count==k,(title,count)
        body+='\n'+r'\Needspace{11\baselineskip}\section*{第一卷原著'+title+'索引（节选）}\n'
        if title=='记号':
            body+=r'\noindent\textbf{译注。}右栏保留原引。对偶和外幂见（\hyperlink{para:0:4.1.5}{4.1.5}），理想层与模层之积见（\hyperlink{para:0:4.1.6}{4.1.6}）。'+'\n'
        body+=head+r'\bottomrule\endfoot'+'\n'+'\n'.join(selected)+r"""
\end{longtable}
\endgroup
"""
    body=re.sub(r'\\egapar\{([0-9.]+)\}',r'\g<0>\\hypertarget{r47:0:\1}{}',body)
    return body.replace(r'\hyperlink{para:0:',r'\hyperlink{r47:0:').replace(r'\hyperlink{para:1:2.3.2}{2.3.2}','2.3.2')
