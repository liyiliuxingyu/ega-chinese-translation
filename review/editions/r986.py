"""第四章第四分册勘误与增补清单三 B 部第 32 至 53 项及卷末印记。"""
from delta import apply


def revise(book):
    return apply(book, 'r986')


def reader(book):
    intro = book.index('% BEGIN A.tex')
    first = book.index('\\Corr{32}', intro)
    end = book.index('% END B45.tex', first)
    front = r"""
\let\cleardoublepage\clearpage
\raggedbottom
\widowpenalty=10000\clubpenalty=10000
\interfootnotelinepenalty=10000
\setcounter{chapter}{4}
"""
    # 只从首叶借用题名和清单宏，不引入前段的原页目标。
    head = book.index(r'\noindent{\small\textbf{译者说明。}', intro)
    front += book[intro:head]
    return front + book[first:end] + '\n\\endgroup\n'
