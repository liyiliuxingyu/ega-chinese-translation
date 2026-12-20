"""形式光滑与相伴分次环中有限表示的译名。"""
from delta import apply


def revise(book):
    return apply(book, 'r900')


def reader(book):
    a = book.index(r'\egas{19.5.7}{推论}')
    body = book[a:book.index('% END continuations/iv0_19_5b.tex', a)]
    marker = r'\egas{19.5.8}{附注}'
    body = body.replace(marker, r'\clearpage' + marker, 1)
    return r'''\let\cleardoublepage\clearpage
\renewcommand{\newscope}{0-IV}
\setcounter{chapter}{0}
\setcounter{section}{19}
\setcounter{subsection}{5}
\markboth{第零章}{形式光滑与相伴分次环}
\noindent\textbf{第四章第一分册原印第 99 至 \hyperlink{orig:IV.1:100}{100} 页节录}\par
''' + body + '\n'
