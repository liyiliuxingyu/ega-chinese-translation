"""EGA V-H. Collation of the projective pencil, centre and Hilbert functor."""
from delta import apply


def revise(book):
    return apply(book, 'r907')


def reader(book):
    start = book.index(r'\renewcommand{\newscope}{V-H}')
    end = book.index(r'\renewcommand{\newscope}{V-L}', start)
    t = book[start:end]
    parts = [r'\raggedbottom\let\cleardoublepage\clearpage\renewcommand{\newscope}{V-H}\widowpenalty=10000\clubpenalty=10000\interfootnotelinepenalty=10000\begingroup']

    def excerpt(a, b):
        i = t.index(a)
        j = t.index(b, i + len(a))
        parts.append(t[i:j].strip())

    parts.append(r'\subsection*{异扫、超平面截面束及锥投影}')
    parts.append(r'本校样选录篇首的异扫校记、第 10 目首段、第 14 目关于泛中心的讨论、命题（14.4）、普遍图和相关的译者补证。各节仍用法稿原号。')
    excerpt(r'\par\medskip\noindent\textbf{译者补校\quad 法稿文件第 153 页。}', '% BEGIN continuations/v18_batch088.tex')
    parts.append(r'\subsection*{第 10 目\quad 超平面截面束}')
    parts.append(r'\def\codim{\operatorname{codim}}')
    excerpt(r'\egap{10.1}', r'我们把 $L$-预概形')
    parts.append(r'\par\Needspace{14\baselineskip}\subsection*{第 14 目\quad 泛中心与锥投影}')
    parts.append(r'\def\Grass{\operatorname{Grass}}\def\PP{\mathbf P}\def\OO{\mathcal O}\def\Xe{\widetilde X(C_\eta)}\def\Qe{Q(C_\eta)}\def\pe{p_{C_\eta}}\def\Tg{\underline T}\def\Cg{\underline C}\def\XQ{\underline X^{(m)}_{Q(C)}}')
    excerpt(r'为此，仍把上述态射',r'\subsection*{译者补证\quad 中心、投影与关联族}')
    parts.append(r'\par\Needspace{11\baselineskip}\medskip\noindent\textbf{译者补证。}\par')
    excerpt(r'\par\medskip\noindent\textbf{一般中心。}',r'\par\endgroup')
    parts.append(r'\par\Needspace{12\baselineskip}\subsection*{投影在有限子预概形上的限制}')
    excerpt(r'\egas{14.4}',r'\egas{14.5}')
    parts.append(r'\par\Needspace{11\baselineskip}\medskip\noindent\textbf{译者补证与订正。}')
    excerpt(r'\par\medskip\noindent\textbf{（\hyperlink{new:V-H:14.4}{14.4}，a）。}',r'\par\medskip\noindent\textbf{（\hyperlink{new:V-H:14.5}{14.5}）。}')
    parts.append(r'\par\Needspace{10\baselineskip}\subsection*{普遍图及函子态射}')
    excerpt(r'\par\Needspace{7\baselineskip}\hypertarget{leaf:VH:F:90}', r'\subsection*{译者补证与订正\quad 锥投影的微分性质}')
    parts.append(r'\par\Needspace{10\baselineskip}\medskip\noindent\textbf{译者补证。}')
    excerpt(r'\par\medskip\noindent\textbf{普遍图。}',r'\par\endgroup')
    return '\n'.join(parts) + '\n\\endgroup\n'
