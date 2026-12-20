"""EGA V-H. Cross-reference and examples on lifting through a regular section."""
from delta import apply


def revise(book):
    return apply(book, 'r903')


def reader(book):
    start = book.index(r'\renewcommand{\newscope}{V-H}')
    end = book.index(r'\renewcommand{\newscope}{V-L}', start)
    t = book[start:end]
    parts = [r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000\begingroup\def\PD{P^\vee}\def\depth{\operatorname{depth}}\def\codim{\operatorname{codim}}']

    def excerpt(a, b):
        i = t.index(a)
        j = t.index(b, i + len(a))
        parts.append(t[i:j].strip())

    parts.append(r'\subsection*{超平面截面与局部性质的提升}')
    parts.append(r'本校样选录附注（8.15），以及（8.14）与（8.15）的译者补证。沿用法稿记号，$\PD$ 表示射影空间 $P$ 的对偶空间，$Y_\xi$ 是相应超平面在 $X$ 上截出的子预概形。')
    excerpt(r'\egas{8.15}', r'\par\medskip\noindent\hypertarget{leaf:VH:F:48}')
    parts.append(r'\par\Needspace{8\baselineskip}\subsection*{译者补证与反例}')
    excerpt(r'\noindent\textbf{（8.14）的两向证明。}',r'\par\medskip\noindent\textbf{追记中两项放宽的共同反例。}')
    return '\n'.join(parts) + '\n\\endgroup\n'
