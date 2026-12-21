"""EGA V-H. Grassmann schemes and linear projections."""
from delta import apply


def revise(book):
    return apply(book, 'r915')


def reader(book):
    start = book.index(r'\renewcommand{\newscope}{V-H}')
    end = book.index(r'\renewcommand{\newscope}{V-L}', start)
    t = book[start:end]
    parts = [r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000\begingroup\def\OO{\mathcal O}\def\PP{\mathbf P}']

    def excerpt(a, b):
        i = t.index(a)
        j = t.index(b, i + len(a))
        parts.append(t[i:j].strip())

    parts.append(r'\subsection*{第 11 目\quad Grassmann 概形}')
    parts.append(r'本校样选录第 11 目及译者补证，末附第 14 目篇首关于锥投影的说明。')
    excerpt(r'\source{法稿文件第 \hyperlink{leaf:VH:F:60}{60} 页目题',r'% END continuations/v19_section11.tex')
    parts.append(r'\par\Needspace{12\baselineskip}\subsection*{第 14 目\quad 锥投影}')
    excerpt(r'\noindent\textbf{附记。}\hypertarget{leaf:VH:E:54}',r'为此，先把 $P(G)$ 解释为')
    return '\n'.join(parts) + '\n\\endgroup\n'
