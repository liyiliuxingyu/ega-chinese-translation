"""第二卷分次模的有限性、扭转的换底与原页核对。"""
from delta import apply


def revise(book):
    return apply(book, 'r992')


def reader(book):
    import re
    a = book.index(r'\subsection{有限性条件}\hypertarget{heading:2:2.7}')
    b = book.index(r'\subsection{概形 \texorpdfstring{$\Proj(S)$}{Proj(S)} 的闭子概形}', a)
    part = book[a:b].replace(r'\hyperlink{para:2:', r'\hyperlink{sample:II:')
    part = re.sub(r'\\ega(?:statement|par)\{([\d.]+)\}(?:\{[^{}]+\})?',
                  lambda m: m[0] + r'\hypertarget{sample:II:' + m[1] + r'}{}\ignorespaces', part)
    return r'''\let\cleardoublepage\clearpage
\renewcommand{\B}{\mathscr B}
\setcounter{chapter}{2}
\setcounter{section}{2}
\setcounter{subsection}{6}
\markboth{第二章}{有限性条件与函子性}
\hypertarget{orig:II:38}{}
''' + part
