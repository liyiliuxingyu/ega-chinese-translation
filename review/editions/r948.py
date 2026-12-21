"""第三卷第二分册的外幂公式与半连续性原注所引书目。"""
from delta import apply


def revise(book):
    return apply(book, 'r948')


def reader(book):
    def span(begin, end):
        i = book.index(begin)
        return book[i:book.index(end, i+len(begin))].strip()+'\n'

    a = span('现在假设局部环 $A$ '+r'\emph{正则}且维数为 $n$。', r'\par\Needspace{12\baselineskip}')
    b = span(r'\egas{7.7.5}{定理}\hypertarget{cov:3:7.7.5}', r'\par\Needspace{10\baselineskip}')
    lines = [r"""\let\cleardoublepage\clearpage
\raggedbottom
\setcounter{chapter}{3}
\renewcommand{\newscope}{III-2}
\markboth{第 III 章　凝聚层的上同调研究（续）}{外幂公式与半连续性原注}
\noindent\textbf{（7.6.11）末段及译者补证、补例}\par
\noindent 第三卷第二分册第 65 页，连续页码 197。\par\smallskip
""", a, r"""
\medskip
\noindent\textbf{（7.7.5）首项与原注}\par
\noindent 第三卷第二分册第 67 页，连续页码 199。\par
""", b, r"""
\medskip\noindent\textbf{第一卷所列参考文献节录}\par
\noindent 原目录列本册第 215 页，底本文件第 213 页未印页码。下列三项按原编号摘排。\par
"""]
    for key in ('3', '5', '17'):
        mark = r'\bibitem['+key+']{b'+key+'}'
        i = book.index(mark)+len(mark)
        item = book[i:book.index(r'\bibitem[', i)].strip()
        lines += [r'\par\smallskip\noindent\hypertarget{cite.b'+key+'}{}['+key+'] '+item+r'\par']
    return '\n'.join(lines)+'\n'
