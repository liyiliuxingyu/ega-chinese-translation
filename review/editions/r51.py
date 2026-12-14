"""EGA I, chapter 0, 5.4–5.5 and the relevant errata and index entries."""
import re

from delta import apply


def revise(book):
    return apply(book, 'r51')


def reader(book):
    def part(a,b):
        i=book.index(a)
        return book[i:book.index(b,i)].strip()+'\n'
    def row(a):
        return part(a,'\n')
    def entries(name,size):
        block=part('% BEGIN '+name+'.tex','% END '+name+'.tex')
        rows=[]
        for line in block.splitlines():
            if line.startswith(r'\multicolumn'):
                heading=line
            if '&' in line and re.search(r'para:0:5\.[45]\.',line):
                if heading not in rows:
                    rows.append(heading)
                rows.append(line)
        assert sum('&' in s for s in rows)==size
        return (block[block.index(r'\begingroup\small'):block.index(r'\multicolumn')]+
                '\n'.join(rows)+'\n\\end{longtable}\n\\endgroup\n')
    body=r"""\setcounter{chapter}{0}
\setcounter{section}{5}
\setcounter{subsection}{3}
\markboth{第 0 章\quad 预备知识}{拟凝聚层与凝聚层}
\raggedbottom
\hypertarget{orig:I:48}{}
""" + part(r'\subsection{局部自由层}\hypertarget{heading:0:5.4}', '% END chapters/ch0_s5.tex')
    # The replacement in Err III 2 is already printed in full after 5.4.3.
    body=body.replace(r'\hyperlink{errIII:2}{清单二 B}',r'清单二 B')
    body+=r"""
\Needspace{11\baselineskip}
\section*{勘误与增补（清单一，节选）}
\src{第二卷，217}
\begin{description}[style=standard,leftmargin=2em]
""" + row(r'\item[（0，5.4.1）]')+r"""
\end{description}
\Needspace{16\baselineskip}
\section*{第一卷记号索引（节选）}
""" + entries('notation_index',6) + r"""
\Needspace{17\baselineskip}
\section*{第一卷术语索引（节选）}
""" + entries('terminology_index',7)
    assert body.count(r'\egapar{')==15 and body.count(r'\tag{')==5
    assert body.count(r'\origfootnote{')==2 and body.count(r'\begin{tikzcd}')==1
    body=re.sub(r'\\egapar\{([0-9.]+)\}',r'\g<0>\\hypertarget{r51:0:\1}{}',body)
    return body.replace(r'\hyperlink{para:0:',r'\hyperlink{r51:0:')
