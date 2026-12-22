"""射影丛篇，底模、分割与可逆模的次数。"""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1040')


def reader(book):
    def excerpt(first, last):
        i = book.index(first)
        return book[i:book.index(last, i)].strip() + '\n'

    body = r"""\let\cleardoublepage\clearpage
\raggedbottom\setcounter{chapter}{5}
\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000
\markboth{第五章射影丛篇}{可逆模的次数}
\begingroup\def\newscope{V-L}
\def\EE{\mathscr E}\def\MM{\mathscr M}\def\Pic{\operatorname{Pic}}
\def\Sym{\operatorname{Sym}}\def\Proj{\operatorname{Proj}}
\noindent\textbf{射影丛篇第 1 目节录}\par
"""
    body += excerpt(r'\noindent\textbf{1. 确定射影丛上的可逆层。',
                    r'\medskip\noindent\textbf{定理 \hyperlink{new:V-L:1.1}{1.1} 的证明。}')
    body += r'\par\medskip\noindent\textbf{定理 1.1 的证明节录。}' + '\n'
    body += excerpt(r'至于 $\MM$ 在唯一同构意义下的唯一性，可', '% end r630')
    body += r'\par\Needspace{5\baselineskip}' + '\n'
    body += excerpt(r'\medskip\noindent\textbf{\hyperlink{new:V-L:1.4}{1.4} 的一种变式。}',
                    r"若 $\LL=g^*(\OO_{P'}(1))$ 为 $n$ 次")
    body = body.replace(r'\medskip\noindent\textbf{射影丛之间的态射。}',
                        r'\Needspace{8\baselineskip}\medskip\noindent\textbf{射影丛之间的态射。}')
    body = body.replace('在此基础上有下述推论。', r'\par\noindent 在此基础上有下述推论。')
    body = body.replace(r'\medskip\noindent\textbf{译者辨正。}', r'\Needspace{6\baselineskip}\medskip\noindent\textbf{译者辨正。}')
    body += r'\endgroup' + '\n'
    keys = set(re.findall(r'\\ega[ps]\{([\d.]+)\}', body))
    body = re.sub(r'\\egas\{([\d.]+)\}\{[^{}]*\}', lambda m: m[0] + r'\hypertarget{r1040:row:' + m[1] + '}{}', body)
    return re.sub(r'\\hyperlink\{new:V-L:([\d.]+)\}',
                  lambda m: r'\hyperlink{r1040:row:' + m[1] + '}' if m[1] in keys else m[0], body)
