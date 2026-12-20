"""第二卷书末、清单一的带号式和目录定位。"""
import re
from delta import apply


def revise(book):
    return apply(book, 'r874')


def reader(book):
    a = book.index('% BEGIN backmatter/volume_II.tex')
    body = r"""\let\cleardoublepage\clearpage
\raggedbottom
\interfootnotelinepenalty=10000
\widowpenalty=10000\clubpenalty=10000
""" + book[a:book.index('% END backmatter/volume_II.tex', a)]

    # Chapter II heading links only exist in the full volume.
    body = re.sub(r'\\hyperlink\{heading:2:[^{}]+\}', '', body)
    # Matching first-chapter numbers belong to another chapter outside this proof.
    body = re.sub(r'\\hyperlink\{para:1:[^{}]+\}\{([^{}]*)\}', r'\1', body)
    # Preserve links within this excerpt when the standalone builder strips references to absent entries.
    entries = set(re.findall(r'\\ega(?:par|statement)\{([\d.]+)\}', body))
    body = re.sub(r'\\ega(?:par\{([\d.]+)\}|statement\{([\d.]+)\}\{[^{}]+\})',
                  lambda m: m[0] + r'\hypertarget{r874:row:' + (m[1] or m[2]) + '}{}', body)
    return re.sub(r'\\hyperlink\{para:2:([\d.]+)\}',
                  lambda m: r'\hyperlink{r874:row:' + m[1] + '}' if m[1] in entries else m[0], body)
