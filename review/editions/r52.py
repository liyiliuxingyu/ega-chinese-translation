"""EGA I, Chapter 0 §6. The printed sequence goes from 6.7.6 to 6.7.8."""
import re

from delta import apply


def revise(book):
    return apply(book, 'r52')


def reader(book):
    def part(a,b):
        i=book.index(a)
        return book[i:book.index(b,i)].strip()+'\n'

    body=r"""\setcounter{chapter}{0}
\setcounter{section}{5}
\renewcommand{\B}{\mathfrak B}
\raggedbottom
\interfootnotelinepenalty=10000
\markboth{第 0 章\quad 预备知识}{平坦性}
\hypertarget{orig:I:54}{}%
""" + part('% BEGIN chapters/ch0_s6.tex','% END chapters/ch0_s6.tex') + r"""
\Needspace{10\baselineskip}
\section*{勘误与增补（清单一，节选）}
\src{第二卷，217}
\begin{description}[style=standard,leftmargin=2em]
""" + part(r'\item[（0，6.6.2）]',r'\item[（0，7.2.9）]')+r"""
\end{description}
\Needspace{8\baselineskip}
\section*{第一卷原著参考文献（节选）}
\begin{list}{}{\setlength{\leftmargin}{2.6em}\setlength{\labelwidth}{2.1em}}
""" + part(r'\bibitem[16]{b16}',r'\bibitem[17]{b17}')+r"""
\end{list}
"""
    for name,title,k in [('notation_index','记号',1),('terminology_index','术语',6)]:
        table=part('% BEGIN '+name+'.tex','% END '+name+'.tex')
        head,rows=table[table.index(r'\begingroup\small'):].split(r'\bottomrule\endfoot')
        selected=[]
        count=0
        for line in rows.splitlines():
            if line.startswith(r'\multicolumn'):
                caption=line
            if '&' in line and re.search(r'(?:para|heading):0:6\.',line):
                if caption not in selected:
                    selected.append(caption)
                selected.append(line)
                count+=1
        assert count==k,(title,count)
        body+='\n'+r'\Needspace{'+str(k+9)+r'\baselineskip}\section*{第一卷原著'+title+'索引（节选）}\n'
        body+=head+r'\bottomrule\endfoot'+'\n'+'\n'.join(selected)+r"""
\end{longtable}
\endgroup
"""
    assert body.count(r'\egapar{')==30 and body.count(r'\tag{')==2
    assert body.count(r'\origfootnote{')==1 and r'\begin{tikzcd}' not in body
    body=re.sub(r'\\egapar\{([0-9.]+)\}',r'\g<0>\\hypertarget{r52:0:\1}{}',body)
    return body.replace(r'\hyperlink{para:0:',r'\hyperlink{r52:0:')
