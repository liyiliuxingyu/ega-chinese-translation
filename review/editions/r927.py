"""EGA V-H. Veronese embeddings and the degree of general contact."""
from delta import apply


def revise(book):
    return apply(book, 'r927')


def reader(book):
    start = book.index(r'\renewcommand{\newscope}{V-H}')
    end = book.index(r'\renewcommand{\newscope}{V-L}', start)
    t = book[start:end]
    parts = [r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000\begingroup\def\OO{\mathcal O}\def\PP{\mathbf P}']

    def excerpt(a, b):
        i = t.index(a)
        j = t.index(b, i + len(a))
        parts.append(t[i:j].strip())

    excerpt(r'\hypertarget{leaf:VH:F:53}',r'% DOT_IMPORT 14 9.3')
    parts.append(r'\clearpage\subsection*{第 12 至 14 目中引第 9 目的各段}')
    parts.append(r'\def\cod{\operatorname{codim}}\def\Xe{\widetilde X(C_\eta)}\def\Qe{Q(C_\eta)}\def\pe{p_{C_\eta}}')
    parts.append(r'\noindent\textbf{第 12 目}\par')
    excerpt(r'\hypertarget{leaf:VH:E:48}', '\n')
    parts.append(r'\par\medskip\noindent\textbf{第 13 目}\par')
    excerpt(r'\egas{13.3}{引理}', r'暂且承认这个引理。')
    parts.append(r'\par\noindent\textbf{第 13 目补记节录}\par')
    excerpt(r'这是给\hyperlink{heading:VH:9}{第 9 目}的一项补记',r'\hypertarget{leaf:VH:E:52}')
    excerpt(r'\hypertarget{leaf:VH:F:80}', '\n\n')
    parts.append(r'\par\medskip\noindent\textbf{第 14 目}\par')
    excerpt(r'锥投影还有更精细的性质，', '\n\n')
    return '\n'.join(parts) + '\n\\endgroup\n'
