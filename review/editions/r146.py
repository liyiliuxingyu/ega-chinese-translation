"""EGA III.2, front leaves, 6.1, two index terms and original contents."""
from delta import apply


def revise(book):
    return apply(book, 'r146')


def reader(book):
    def part(a,b):
        i=book.index(a)
        return book[i:book.index(b,i)].strip()+'\n'

    body=part(r'% begin r146',r'% end r146')
    front=part(r'% begin r146 leaves',r'% end r146 leaves')
    assert body.count(r'\egap{')==4 and body.count(r'\hypertarget{hypt:3:')==4
    assert body.count(r'\hypertarget{orig:III.2:')==2
    assert front.count(r'\hypertarget{leaf:III.2:')==3
    assert front.count(r'\begin{tikzpicture}')==1 and front.count(' -- cycle')==12
    toc=part(r'\section*{原著目录}'+'\n'+r'\addcontentsline{toc}{section}{第三卷第二部分原著目录}',
             '% END backmatter/volume_III_2.tex')
    assert toc.count(' & ')==23
    toc=toc.replace('链接跳至相应正文。','选排本仅保留本段内的链接。')
    terms=[part(k,'\n') for k in (r'同伦的复形 & \hyperlink{hypt:3:6.1.4}',r'同伦等价 & \hyperlink{hypt:3:6.1.4}')]
    foot=part(r'\orig{本定理的一个特例已见于 Chow 和 Igusa','}函数')
    assert 'Grauert [5]' in foot
    bib=''
    for n in [3,5]:
        a=r'\bibitem['+str(n)+']{b'+str(n)+'}'
        bib+=part(a,r'\bibitem['+str(n+1)+']{b'+str(n+1)+'}').replace(
            a,r'\par\smallskip\noindent\textbf{['+str(n)+']} ')
    return r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\setcounter{chapter}{3}
\renewcommand{\newscope}{III-2}
\markboth{第三卷第二分册}{档案附页、题名页与版权页}
"""+front+r"""
\clearpage
\markboth{第 III 章　凝聚层的上同调研究（续）}{第 6 节　局部与整体 Tor 函子及 Künneth 公式}
"""+body+r"""
\clearpage
\markboth{第三卷第二分册}{术语索引、原注与书目节选}
\noindent\textbf{第三卷第二分册术语索引节选}\par
\begin{longtable}{@{}l@{\extracolsep{\fill}}r@{}}
\toprule
术语 & 原著条目\\\midrule
"""+''.join(terms)+r"""\bottomrule
\end{longtable}
\noindent\textbf{（7.7.5）第一项的原注}\par\smallskip
"""+foot[len(r'\orig{'):].rstrip()+r"""
\par\medskip
\noindent\textbf{第一卷书目节选}\par
"""+bib+r"""
\clearpage
\markboth{第三卷第二分册}{原著目录}
"""+toc
