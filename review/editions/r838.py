"""第二卷第 3 节的带号式、交换图与原目录。"""
import re
from delta import apply


def revise(book):
    return apply(book, 'r838')


def reader(book):
    a = book.index('\\section{分次代数层的齐次谱}\\hypertarget{heading:2:3}{}')
    body = r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\widowpenalty=10000\clubpenalty=10000
\setcounter{chapter}{2}\setcounter{section}{2}\setcounter{subsection}{0}
\renewcommand{\B}{\mathscr B}
\markboth{第二章}{若干类态射的初等整体研究}
""" + book[a:book.index('\\section{射影丛。丰沛层}\\hypertarget{heading:2:4}{}', a)]

    c = book.index(r'\hypertarget{orig:II:213}{}')
    toc = book[c:book.index(r'\hypertarget{leaf:II:213}{}', c)]
    keys = ['heading:2:3', 'heading:2:3.1', 'heading:2:3.2', 'heading:2:3.3', 'heading:2:3.4', 'heading:2:3.5', 'heading:2:3.6', 'heading:2:3.7', 'heading:2:3.8']
    lines = [ln for ln in toc.splitlines() if any(r'\hyperlink{'+key+'}{' in ln for key in keys)]
    if len(lines) != len(keys):
        raise ValueError('目录行数不符')
    body += r"""
\clearpage
\noindent\textbf{第二卷原目录节录}\par
\begingroup\small\renewcommand{\arraystretch}{1.1}
\begin{longtable}{@{}p{0.85\textwidth}@{\hspace{1em}}r@{}}
\toprule 内容 & 原书页码\\\midrule\endfirsthead
\toprule 内容 & 原书页码\\\midrule\endhead\bottomrule\endfoot
""" + '\n'.join(lines) + r"""
\end{longtable}\endgroup
"""

    # Matching first-chapter numbers belong to another chapter outside this proof.
    body = re.sub(r'\\hyperlink\{para:1:[^{}]+\}\{([^{}]*)\}', r'\1', body)
    # Preserve links within this excerpt when the standalone builder strips references to absent entries.
    entries = set(re.findall(r'\\ega(?:par|statement)\{([\d.]+)\}', body))
    body = re.sub(r'\\ega(?:par\{([\d.]+)\}|statement\{([\d.]+)\}\{[^{}]+\})',
                  lambda m: m[0] + r'\hypertarget{r838:row:' + (m[1] or m[2]) + '}{}', body)
    return re.sub(r'\\hyperlink\{para:2:([\d.]+)\}',
                  lambda m: r'\hyperlink{r838:row:' + m[1] + '}' if m[1] in entries else m[0], body)
