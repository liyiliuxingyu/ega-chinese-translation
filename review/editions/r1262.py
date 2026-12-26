"""第二卷（2.8.14）分次同态与同态层的基变换。"""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1262')


def reader(book):
    a = book.index('\\egapar{2.8.13}', book.index('% BEGIN text/ch2.tex'))
    body = book[a:book.index('\\egapar{2.8.15}', a)]
    body = re.sub(r'(?m)^\\src\{[^\n]+\}\n', '', body)
    ids = set(re.findall(r'\\ega(?:par|statement)\{([\d.]+)\}', body))
    body = re.sub(r'\\hyperlink\{para:2:([\d.]+)\}',
                  lambda m: m[0].replace(r'\hyperlink',r'\iiProofLink') if m[1] in ids else m[0],body)
    return r"""\let\cleardoublepage\clearpage
\let\iiProofLink\hyperlink
\raggedbottom\clubpenalty=10000\widowpenalty=10000\interfootnotelinepenalty=10000
\renewcommand{\B}{\mathscr B}
\setcounter{chapter}{2}\setcounter{section}{2}\setcounter{subsection}{8}
\markboth{第二卷}{分次同态与同态层的基变换}
\hypertarget{orig:II:46}{}
\src{\hyperlink{orig:II:46}{46}、\hyperlink{orig:II:47}{47}}
""" + body + '\n'
