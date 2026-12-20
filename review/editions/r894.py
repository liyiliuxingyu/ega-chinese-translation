"""第四章第四分册相对切层、外微分和模的主部层。"""
import re
from delta import apply


def revise(book):
    return apply(book, 'r894')


def reader(book):
    a = book.index('\\subsection{相对切层与切丛。导子}\\label{toc:iv4:7}')
    body = r"""\let\cleardoublepage\clearpage\raggedbottom
\widowpenalty=10000\clubpenalty=10000
\interfootnotelinepenalty=10000
\setcounter{chapter}{4}
\markboth{第四章第四分册}{第四章第四分册}
\renewcommand{\newscope}{IV-16}\setcounter{section}{16}\setcounter{subsection}{4}
""" + book[a:book.index('\\subsection[微分算子]{微分算子\\protect\\origfootnote{关于更一般的形式体系，参见文献 \\hyperlink{iv4:bib:42}{[42]} 的报告 VII，由 P. Gabriel 撰写。}}\\label{toc:iv4:10}', a)]
    top = book.index('% BEGIN section21-backmatter-contents-body.tex')
    bottom = book.index('% END section21-backmatter-contents-body.tex', top)
    rows = [line for line in book[top:bottom].splitlines()
            if line.startswith(r'\egatocrow{') and any(
              r'\hyperref[toc:iv4:'+str(i)+']' in line for i in range(7, 10))]
    if len(rows) != 10 - 7:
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
