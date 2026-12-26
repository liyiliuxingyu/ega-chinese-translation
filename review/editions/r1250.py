"""第二卷（8.11.7）收缩的唯一性与补集上的同构。"""
import re
from delta import apply


def revise(book):
    return apply(book, 'r1250')


def reader(book):
    a = book.index('\\egastatement{8.11.5}{引理}', book.index('% BEGIN text/ch2.tex'))
    body = book[a:book.index('\\egastatement{8.11.8}{注记}', a)]
    body = re.sub(r'(?m)^\\src\{[^\n]+\}\n', '', body)
    ids = set(re.findall(r'\\ega(?:par|statement)\{([\d.]+)\}', body))
    body = re.sub(r'\\hyperlink\{para:2:([\d.]+)\}',
                  lambda m: m[0].replace(r'\hyperlink',r'\iiProofLink') if m[1] in ids else m[0],body)
    return r"""\let\cleardoublepage\clearpage
\let\iiProofLink\hyperlink
\raggedbottom\clubpenalty=10000\widowpenalty=10000\interfootnotelinepenalty=10000
\renewcommand{\B}{\mathscr B}
\setcounter{chapter}{2}\setcounter{section}{8}\setcounter{subsection}{11}
\markboth{第二卷}{收缩的唯一性与补集上的同构}
\hypertarget{orig:II:190}{}
\src{\hyperlink{orig:II:190}{190}、\hyperlink{orig:II:191}{191}}
""" + body + '\n'
