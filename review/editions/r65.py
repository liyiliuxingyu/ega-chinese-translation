"""EGA I, Chapter 0, 7.6 to 7.8 with Errata II A on 7.6.9."""
import re

from delta import apply


def revise(book):
    return apply(book, 'r65')


def reader(book):
    def part(a,b):
        i=book.index(a)
        return book[i:book.index(b,i)].strip()+'\n'

    body=r"""\setcounter{chapter}{0}
\setcounter{section}{7}
\setcounter{subsection}{5}
\renewcommand{\B}{\mathfrak B}
\raggedbottom
\interfootnotelinepenalty=10000
\markboth{第 0 章\quad 预备知识}{进制环}
\hypertarget{orig:I:72}{}%
""" + part('% BEGIN chapters/ch0_s7_6.tex','% END chapters/ch0_s7_8.tex') + r"""
\Needspace{8\baselineskip}
\section*{勘误与增补（节选）}
\src{清单二 A，第三卷第二分册，累计页码 217}
""" + next(row for row in book.splitlines() if row.startswith(r'\newcommand{\typo}[2]'))+'\n'
    body+=part(r'\typo{$0_{\mathrm I}$，7.6.9}', '\n')
    for name,title,k in [('notation_index','记号',6),('terminology_index','术语',3)]:
        table=part('% BEGIN '+name+'.tex','% END '+name+'.tex')
        head,rows=table[table.index(r'\begingroup\small'):].split(r'\bottomrule\endfoot')
        selected=[]
        count=0
        for line in rows.splitlines():
            if line.startswith(r'\multicolumn'):
                caption=line
            if '&' in line and re.search(r'para:0:7\.[678]\.',line):
                if caption not in selected:
                    selected.append(caption)
                selected.append(line)
                count+=1
        assert count==k,(title,count)
        body+='\n'+r'\Needspace{'+str(k+10)+r'\baselineskip}\section*{第一卷原著'+title+'索引（节选）}\n'
        if title=='记号':
            body+=r'\noindent\textbf{译注。}'+part('原索引中两处（0，','原印第217页将')
        body+=head+r'\bottomrule\endfoot'+'\n'+'\n'.join(selected)+'\n'+r'\end{longtable}'+'\n'
        body+=r'\endgroup'+'\n'
    assert body.count(r'\egapar{')==14 and body.count(r'\egastatement{')==15
    body=re.sub(r'\\ega(?:par\{([0-9.]+)\}|statement\{([0-9.]+)\}\{[^{}]+\})',
                lambda m:m[0]+r'\hypertarget{r65:0:'+(m[1] or m[2])+'}{}',body)
    return body.replace(r'\hyperlink{para:0:',r'\hyperlink{r65:0:')
