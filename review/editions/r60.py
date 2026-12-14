"""EGA I, Chapter 0, 7.3 to 7.5."""
import re

from delta import apply


def revise(book):
    return apply(book, 'r60')


def reader(book):
    def part(a,b):
        i=book.index(a)
        return book[i:book.index(b,i)].strip()+'\n'

    body=r"""\setcounter{chapter}{0}
\setcounter{section}{7}
\setcounter{subsection}{2}
\renewcommand{\B}{\mathfrak B}
\raggedbottom
\interfootnotelinepenalty=10000
\markboth{第 0 章\quad 预备知识}{进制环}
\hypertarget{orig:I:66}{}%
""" + part('% BEGIN chapters/ch0_s7_3.tex','% END chapters/ch0_s7_5.tex') + r"""
\Needspace{12\baselineskip}
\section*{第一卷原著参考文献（节选）}
\begin{list}{}{\setlength{\leftmargin}{2.6em}\setlength{\labelwidth}{2.1em}}
""" + part(r'\bibitem[1]{b1}',r'\bibitem[2]{b2}')+part(r'\bibitem[11]{b11}',r'\bibitem[12]{b12}')+r"""
\end{list}
"""
    for name,title,k in [('notation_index','记号',2),('terminology_index','术语',2)]:
        table=part('% BEGIN '+name+'.tex','% END '+name+'.tex')
        head,rows=table[table.index(r'\begingroup\small'):].split(r'\bottomrule\endfoot')
        selected=[]
        count=0
        for line in rows.splitlines():
            if line.startswith(r'\multicolumn'):
                caption=line
            if '&' in line and re.search(r'para:0:7\.[345]\.',line):
                if caption not in selected:
                    selected.append(caption)
                selected.append(line)
                count+=1
        assert count==k,(title,count)
        body+='\n'+r'\Needspace{'+str(k+10)+r'\baselineskip}\section*{第一卷原著'+title+'索引（节选）}\n'
        body+=head+r'\bottomrule\endfoot'+'\n'+'\n'.join(selected)+'\n'+r'\end{longtable}'+'\n'
        body+=r'\endgroup'+'\n'
    assert body.count(r'\egapar{')==5 and body.count(r'\egastatement{')==13
    body=re.sub(r'\\ega(?:par\{([0-9.]+)\}|statement\{([0-9.]+)\}\{[^{}]+\})',
                lambda m:m[0]+r'\hypertarget{r60:0:'+(m[1] or m[2])+'}{}',body)
    return body.replace(r'\hyperlink{para:0:',r'\hyperlink{r60:0:')
