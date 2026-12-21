"""第四章第四分册 Ramanujam 与 Samuel 定理和相对除子。"""
import re
from delta import apply


def revise(book):
    return apply(book, 'r970')


def reader(book):
    a = book.index('% BEGIN section21-14a-body.tex')
    body = r"""\let\cleardoublepage\clearpage\raggedbottom
\widowpenalty=10000\clubpenalty=10000
\interfootnotelinepenalty=10000
\setcounter{chapter}{4}
\markboth{第四章第四分册}{第四章第四分册}
\renewcommand{\newscope}{IV-21}\setcounter{section}{21}\setcounter{subsection}{13}
""" + book[a:book.index('% BEGIN section21-backmatter-a-body.tex', a)]
    top = book.index('% BEGIN section21-backmatter-contents-body.tex')
    bottom = book.index('% END section21-backmatter-contents-body.tex', top)
    rows = [line for line in book[top:bottom].splitlines()
            if line.startswith(r'\egatocrow{') and any(
              r'\hyperref[toc:iv4:'+str(i)+']' in line for i in range(77, 79))]
    if len(rows) != 79 - 77:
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
