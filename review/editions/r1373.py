"""EGA I, radical, nilradical and the radical of a ring."""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1373')


def reader(book):
    def extract(left,right):
        a = book.index(left)
        return book[a:book.index(right,a)].strip()
    a = extract(r'\egapar{1.1.1}',r'\subsection{分式模与分式环}')
    b = extract(r'\egastatement{7.1.10}{命题}',r'% END chapters/ch0_s7_1.tex')
    c = extract(r'\egastatement{7.3.5}{推论}',r'\egastatement{7.3.6}{推论}')
    hd = r"""\let\cleardoublepage\clearpage\raggedbottom
\setcounter{chapter}{0}\markboth{第一卷　第零章}{理想的根、幂零根与雅各布森根}
\section*{理想的根、环的幂零根与雅各布森根}
\src{12}
"""
    ix = extract('理想的根&0，','局部自由 $\\OO_X$-模层的秩&')
    toc = next(s for s in book.splitlines() if s.startswith(r'1.1\quad 理想的根、环的幂零根'))
    end = r"""
\medskip
\noindent\textbf{术语索引与原目录}\par
\begin{center}
\begin{tabular}{@{}ll@{}}
\toprule
\multicolumn{2}{@{}l}{\small 原印第 223 页}\\
""" + ix + r"""
\midrule
\multicolumn{2}{@{}l}{\small 原印第 225 页}\\
""" + toc.replace('heading:0:1.1','pick:1373:head') + r"""
\bottomrule
\end{tabular}
\end{center}
"""
    buf = (r'\hypertarget{pick:1373:head}{}' + hd + a + '\n' + end +
           r'\clearpage\section*{定义理想与可逆元}\src{62}' + '\n' + b + '\n' +
           r'\clearpage\section*{忠实平坦性与分离性}\src{67、68}' + '\n' + c + '\n')
    for m in list(re.finditer(r'\\ega(?:par|statement)\{([\d.]+)\}',buf)):
        key = 'pick:1373:'+m[1]
        buf = buf.replace(m[0],r'\par\hypertarget{'+key+'}{}'+m[0],1)
        buf = buf.replace('{para:0:'+m[1]+'}', '{'+key+'}')
    return buf
