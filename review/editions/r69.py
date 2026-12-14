"""EGA I. Collation of ideal symbols in Chapters 0 and I."""
import re

from delta import apply


def revise(book):
    return apply(book, 'r69')


def reader(book):
    def part(a,b):
        i=book.index(a)
        return book[i:book.index(b,i)].strip()+'\n'

    body=r"""\let\cleardoublepage\clearpage
\renewcommand{\B}{\mathfrak B}
\raggedbottom
\interfootnotelinepenalty=10000
\chapter*{第一卷理想与理想层记号校样}
\markboth{第一卷}{理想与理想层记号}
\noindent\textbf{选排说明。}以下按原印顺序选排各条，章号与条号均从原书。哥特体 $\frJ$ 用于环的理想，花体 $\mathscr I,\J$ 用于理想层。（I，\hyperlink{para:1:4.1.9}{4.1.9}）同时用到两个花体字母。末附相关勘误及索引。
"""
    rows=[
        (0,'1','11','1.0.2','1.0.5'),
        (0,'6','55','6.1.1','6.1.2'),
        (0,'6','55','6.1.4',None),
        (0,'6','56','6.2.3',None),
        (0,'6','59、60','6.7.3','6.7.4'),
        (0,'7_6','73','7.6.9','7.6.10'),
        (1,'4_1','119—122','4.1.2','4.1.10'),
        (1,'4_4','126','4.4.5',None)
    ]
    entry=r'\\ega(?:par|statement)\{'
    for ch,sec,pg,first,stop in rows:
        fn=f'chapters/ch{ch}_s{sec}.tex'
        chunk=part('% BEGIN '+fn,'% END '+fn)
        def pos(key):
            return re.search(entry+re.escape(key)+r'\}',chunk).start()
        excerpt=chunk[pos(first):pos(stop) if stop else None]
        if not stop:
            excerpt=excerpt.split(r'\Needspace{',1)[0]
        body+='\n'+r'\par\Needspace{8\baselineskip}\setcounter{chapter}{'+str(ch)+'}\n'
        body+=r'\noindent\textbf{第 '+('I' if ch else '0')+' 章}\n'+r'\src{'+pg+'}\n'
        body+=re.sub(r'\\ega(?:par\{([0-9.]+)\}|statement\{([0-9.]+)\}\{[^{}]+\})',
                    lambda m:m[0]+r'\hypertarget{r69:'+str(ch)+':'+(m[1] or m[2])+'}{}',excerpt.strip())+'\n'

    body+=r"""
\Needspace{11\baselineskip}
\section*{勘误与增补（节选）}
\src{清单一，第二卷，221}
\begin{description}[style=standard,leftmargin=2em]
""" + part(r'\item[（I，4.4.5）]', '\n')+r"""
\end{description}
\src{清单二 A，第三卷第二分册，累计页码 217}
""" + next(row for row in book.splitlines() if row.startswith(r'\newcommand{\typo}[2]'))+'\n'
    body+=part(r'\typo{$0_{\mathrm I}$，7.6.9}', '\n')

    for name,title,n in [('notation_index','记号',4),('terminology_index','术语',9)]:
        table=part('% BEGIN '+name+'.tex','% END '+name+'.tex')
        head,rows=table[table.index(r'\begingroup\small'):].split(r'\bottomrule\endfoot')
        selected=[]
        count=0
        for line in rows.splitlines():
            if line.startswith(r'\multicolumn'):
                caption=line
            if '&' not in line or not line.startswith((
                    r'$B\mathfrak J,',r'$\J\F$',r'$\Psi^*(\J)',r'$\frJ^\Delta$',
                    '进制环；','预进制环；','理想层&','定义理想层&',r'模 $\frJ$ 约化',
                    '子预概形&','闭子预概形&','由理想层定义的闭子预概形&',r'$\frJ$-进拓扑')):
                continue
            if caption not in selected:
                selected.append(caption)
            selected.append(line)
            count+=1
        assert count==n,(title,count)
        body+='\n'+r'\Needspace{'+str(n+11)+r'\baselineskip}\section*{第一卷原著'+title+'索引（节选）}\n'
        if title=='记号':
            body+=r'\noindent\textbf{译者校勘。}'+part('第 217 页的理想记号','同页（0，')
            body+=r'\noindent 本表右栏保留原引。理想层与模层的积实际见（0，4.1.6）。'+'\n'
        body+=head+r'\bottomrule\endfoot'+'\n'+'\n'.join(selected)+'\n'+r'\end{longtable}'+'\n'
        if title=='术语':
            body+=part(r'\noindent\textsuperscript{1}\textbf{作者原注。}请注意，','\n')
        body+=r'\endgroup'+'\n'
    assert len(re.findall(entry,body))==18
    return body.replace(r'\hyperlink{para:',r'\hyperlink{r69:')
