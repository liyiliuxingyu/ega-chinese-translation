"""EGA I, Chapter 0, 7.1 and 7.2 including Err III 3."""
import re

from delta import apply


def revise(book):
    return apply(book, 'r56')


def reader(book):
    def part(a,b):
        i=book.index(a)
        return book[i:book.index(b,i)].strip()+'\n'

    body=r"""\setcounter{chapter}{0}
\setcounter{section}{6}
\renewcommand{\B}{\mathfrak B}
\raggedbottom
\interfootnotelinepenalty=10000
\markboth{第 0 章\quad 预备知识}{进制环}
\hypertarget{orig:I:60}{}%
""" + part('% BEGIN chapters/ch0_s7_1.tex','% END chapters/ch0_s7_2.tex') + r"""
\Needspace{14\baselineskip}
\section*{勘误与增补（节选）}
\src{清单一，第二卷，217}
\begin{description}[style=standard,leftmargin=2em]
""" + part(r'\item[（0，7.2.9）]',r'\end{description}')+r"""
\end{description}
\src{清单二 B，第三卷第二分册，累计页码 219}
""" + part(r'\newcommand{\errIII}[1]', '\n')+r"""
\hypertarget{r56:err:3}{}%
""" + part(r'\errIII{3}',r'\errIII{4}')+r"""
\Needspace{10\baselineskip}
\section*{第一卷原著参考文献（节选）}
\begin{list}{}{\setlength{\leftmargin}{2.6em}\setlength{\labelwidth}{2.1em}}
""" + part(r'\bibitem[1]{b1}',r'\bibitem[2]{b2}')+r"""
\end{list}
"""
    for name,title,k in [('notation_index','记号',1),('terminology_index','术语',8)]:
        table=part('% BEGIN '+name+'.tex','% END '+name+'.tex')
        head,rows=table[table.index(r'\begingroup\small'):].split(r'\bottomrule\endfoot')
        selected=[]
        count=0
        for line in rows.splitlines():
            if line.startswith(r'\multicolumn'):
                caption=line
            if '&' in line and re.search(r'para:0:7\.[12]\.',line):
                if caption not in selected:
                    selected.append(caption)
                selected.append(line)
                count+=1
        assert count==k,(title,count)
        body+='\n'+r'\Needspace{'+str(k+10)+r'\baselineskip}\section*{第一卷原著'+title+'索引（节选）}\n'
        body+=head+r'\bottomrule\endfoot'+'\n'+'\n'.join(selected)+'\n'+r'\end{longtable}'+'\n'
        if title=='术语':
            body+=part(r'\noindent\textsuperscript{1}\textbf{作者原注。}请注意，','\n')
        body+=r'\endgroup'+'\n'
    assert body.count(r'\egapar{')==3 and body.count(r'\egastatement{')==23
    body=re.sub(r'\\ega(?:par\{([0-9.]+)\}|statement\{([0-9.]+)\}\{[^{}]+\})',
                lambda m:m[0]+r'\hypertarget{r56:0:'+(m[1] or m[2])+'}{}',body)
    return body.replace(r'\hyperlink{para:0:',r'\hyperlink{r56:0:').replace(
        r'\hyperlink{errIII:3}',r'\hyperlink{r56:err:3}')
