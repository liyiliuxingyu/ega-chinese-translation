"""第二卷原页、带号式、图和索引联检。"""
import re
from delta import apply


def revise(book):
    return apply(book, 'r878')


def reader(book):
    a = book.index('% BEGIN text/ch2.tex')
    body = r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\widowpenalty=10000\clubpenalty=10000
""" + book[a:book.index('% END text/ch2.tex', a)]

    a = book.index('% BEGIN backmatter/volume_II.tex')
    body += '\n' + book[a:book.index('% END backmatter/volume_II.tex', a)]
    # Matching first-chapter numbers belong to another chapter outside this proof.
    body = re.sub(r'\\hyperlink\{para:1:[^{}]+\}\{([^{}]*)\}', r'\1', body)
    # Preserve links within this excerpt when the standalone builder strips references to absent entries.
    entries = set(re.findall(r'\\ega(?:par|statement)\{([\d.]+)\}', body))
    body = re.sub(r'\\ega(?:par\{([\d.]+)\}|statement\{([\d.]+)\}\{[^{}]+\})',
                  lambda m: m[0] + r'\hypertarget{r878:row:' + (m[1] or m[2]) + '}{}', body)
    return re.sub(r'\\hyperlink\{para:2:([\d.]+)\}',
                  lambda m: r'\hyperlink{r878:row:' + m[1] + '}' if m[1] in entries else m[0], body)
