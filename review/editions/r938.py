"""第四章第四分册模的正则序列及法向平坦判据。"""
import re
from delta import apply


def revise(book):
    return apply(book, 'r938')


def reader(book):
    a = book.index('\\subsection{\\texorpdfstring{$M$}{M}-正则性的判据}\\label{toc:iv4:50}')
    body = r"""\let\cleardoublepage\clearpage\raggedbottom
\widowpenalty=10000\clubpenalty=10000
\interfootnotelinepenalty=10000
\setcounter{chapter}{4}
\markboth{第四章第四分册}{第四章第四分册}
\renewcommand{\newscope}{IV-19}\setcounter{section}{19}\setcounter{subsection}{4}
""" + book[a:book.index('\\subsection{过渡到射影极限的性质}\\label{toc:iv4:53}', a)]
    top = book.index('% BEGIN section21-backmatter-contents-body.tex')
    bottom = book.index('% END section21-backmatter-contents-body.tex', top)
    rows = [line for line in book[top:bottom].splitlines()
            if line.startswith(r'\egatocrow{') and any(
              r'\hyperref[toc:iv4:'+str(i)+']' in line for i in range(50, 53))]
    if len(rows) != 53 - 50:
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
