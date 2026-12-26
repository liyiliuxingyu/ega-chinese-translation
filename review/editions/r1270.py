"""第二卷（7.3.5）至（7.3.7）有理截面的逐点延拓判据。"""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1270')


def reader(book):
    a = book.index('\\egastatement{7.3.5}{推论}', book.index('% BEGIN text/ch2.tex'))
    body = book[a:book.index('利用（\\hyperlink{para:2:7.3.3}{7.3.3}）的一种逆命题，可以刻画普遍闭态射（分别地，固有态射）。', a)]
    body = re.sub(r'(?m)^\\src\{[^\n]+\}\n', '', body)
    ids = set(re.findall(r'\\ega(?:par|statement)\{([\d.]+)\}', body))
    body = re.sub(r'\\hyperlink\{para:2:([\d.]+)\}',
                  lambda m: m[0].replace(r'\hyperlink',r'\iiProofLink') if m[1] in ids else m[0],body)
    return r"""\let\cleardoublepage\clearpage
\let\iiProofLink\hyperlink
\raggedbottom\clubpenalty=10000\widowpenalty=10000\interfootnotelinepenalty=10000
\renewcommand{\B}{\mathscr B}
\setcounter{chapter}{2}\setcounter{section}{7}\setcounter{subsection}{3}
\markboth{第二卷}{有理截面的逐点延拓判据}
\hypertarget{orig:II:144}{}
\src{\hyperlink{orig:II:144}{144}}
""" + body + '\n'
