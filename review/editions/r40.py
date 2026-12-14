"""EGA I, chapter 0, 1.4 to the end of 1.7."""
import re

from delta import apply


def revise(book):
    return apply(book, 'r40')


def reader(book):
    start = book.index(r'\subsection{乘法子集的变换}\hypertarget{heading:0:1.4}')
    body = book[start:book.index('% END chapters/ch0_s1.tex', start)].strip()
    # The page begins in 1.3 in the book. Here point the number at the first excerpt.
    front = r"""\let\cleardoublepage\clearpage
\raggedbottom
\renewcommand{\B}{\mathfrak B}
\setcounter{chapter}{0}
\chapter*{第 0 章\quad 预备知识}
\section*{§1\quad 分式环（续）}
\setcounter{section}{1}
\setcounter{subsection}{3}
\hypertarget{orig:I:15}{}
"""
    # Explicit proof-only targets let the generic link filter keep chapter 0 links.
    body = re.sub(r'\\egapar\{([0-9.]+)\}', r'\g<0>\\hypertarget{r40:0:\1}{}', body)
    return front + body.replace(r'\hyperlink{para:0:', r'\hyperlink{r40:0:') + '\n'
