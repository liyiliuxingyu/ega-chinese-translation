"""第四章第四分册平展覆盖、迹、有限平展代数和局部结构。"""
import re
from delta import apply


def revise(book):
    return apply(book, 'r914')


def reader(book):
    a = book.index('% BEGIN section18-body.tex')
    body = r"""\let\cleardoublepage\clearpage\raggedbottom
\widowpenalty=10000\clubpenalty=10000
\interfootnotelinepenalty=10000
\setcounter{chapter}{4}
\markboth{第四章第四分册}{第四章第四分册}
\renewcommand{\newscope}{IV-18}\setcounter{section}{17}\setcounter{subsection}{0}
""" + book[a:book.index('\\subsection[亨泽尔局部环]{亨泽尔局部环\\protect\\origfootnote{亨泽尔局部环的概念出自东屋五郎，亨泽尔化的概念出自永田雅宜。这一理论的主要结果也归功于后者。}}\\label{toc:iv4:37}', a)]
    top = book.index('% BEGIN section21-backmatter-contents-body.tex')
    bottom = book.index('% END section21-backmatter-contents-body.tex', top)
    rows = [line for line in book[top:bottom].splitlines()
            if line.startswith(r'\egatocrow{') and any(
              r'\hyperref[toc:iv4:'+str(i)+']' in line for i in range(32, 37))]
    if len(rows) != 37 - 32:
        raise ValueError('目录行数不符')
    body += r"""
\clearpage\noindent\textbf{第四章第四分册原目录节录}\par
\begingroup\small
\setlength{\tabcolsep}{.35em}
\newcommand{\egatocrow}[3]{#1 & #2 & #3\\}
\begin{longtable}{@{}p{.105\linewidth}p{.795\linewidth}r@{}}
\toprule 编号 & 标题 & 页码\\\midrule\endfirsthead
\toprule 编号 & 标题 & 页码\\\midrule\endhead\bottomrule\endfoot
""" + '\n'.join(rows) + r"""
\end{longtable}\endgroup
"""
    return body
